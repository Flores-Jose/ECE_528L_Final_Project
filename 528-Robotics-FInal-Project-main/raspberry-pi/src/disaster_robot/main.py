"""Command-line runtime that composes hardware or mock adapters."""

import argparse
import logging
import time
from typing import Iterable

from .camera import MockCamera, PiCamera3
from .config import RobotConfig
from .delivery import DeliveryManager
from .detector import MockDetector, YoloDetector
from .gps import Here4DroneCAN, MockGPS
from .models import Detection, Position
from .navigation import WaypointNavigator
from .protocol import MockController, SerialController

LOG = logging.getLogger(__name__)


def obstacle_present(detections: Iterable[Detection], labels: Iterable[str], frame_area: int, minimum_ratio: float) -> bool:
    obstacles = {label.lower() for label in labels}
    for detection in detections:
        x1, y1, x2, y2 = detection.box
        area_ratio = max(0, x2 - x1) * max(0, y2 - y1) / max(1, frame_area)
        if detection.label.lower() in obstacles and area_ratio >= minimum_ratio:
            return True
    return False


def run(config: RobotConfig, max_frames: int = 0) -> None:
    mock = bool(config.runtime.get("mock", False))
    width, height = int(config.camera.get("width", 1280)), int(config.camera.get("height", 720))
    camera = MockCamera(width, height) if mock else PiCamera3(width, height, int(config.camera.get("fps", 15)))
    detector = MockDetector() if mock else YoloDetector(
        config.detector["weights"], float(config.detector.get("confidence", 0.6)), config.detector.get("targets", [])
    )
    if mock:
        waypoint = config.waypoints()[0] if config.waypoints() else {"latitude": 0.0, "longitude": 0.0}
        gps = MockGPS([Position(waypoint["latitude"], waypoint["longitude"], 0.0, 3)])
        controller = MockController()
    else:
        gps = Here4DroneCAN(config.gps.get("interface", "can0"), int(config.gps.get("node_id", 120)))
        controller = SerialController(config.controller["port"], int(config.controller.get("baud", 115200)), float(config.controller.get("ack_timeout_s", 0.5)))
    navigator = WaypointNavigator(float(config.navigation.get("arrival_radius_m", 2.5)), int(config.navigation.get("cruise_percent", 35)), float(config.navigation.get("turn_gain", 0.8)))
    delivery = DeliveryManager(config.detector.get("targets", []), int(config.delivery.get("confirmation_frames", 3)), float(config.delivery.get("cooldown_s", 120)), float(config.delivery.get("duplicate_radius_pixels", 160)))
    waypoint_index = 0
    frames = 0
    last_state = None
    LOG.info("Runtime started (mock=%s, delivery_armed=%s)", mock, bool(config.delivery.get("armed", False)))
    try:
        while not max_frames or frames < max_frames:
            frames += 1
            frame = camera.capture()
            detections, annotated = detector.detect(frame)
            blocked = obstacle_present(detections, config.detector.get("obstacle_labels", []), frame.shape[0] * frame.shape[1], float(config.detector.get("obstacle_min_area_ratio", 0.12)))
            position = gps.read()
            fresh = position is not None and time.monotonic() - position.timestamp <= float(config.gps.get("stale_after_s", 2.0))
            safe = fresh and not blocked
            decision = delivery.update(detections, safe=safe, armed=bool(config.delivery.get("armed", False)))
            if decision.state is not last_state:
                LOG.info("Delivery state: %s%s", decision.state.value, f" ({decision.reason})" if decision.reason else "")
                last_state = decision.state
            if decision.stop or blocked or not fresh:
                controller.stop()
            if decision.deliver:
                controller.deliver()
            elif not decision.stop and not blocked and fresh and waypoint_index < len(config.waypoints()):
                waypoint = config.waypoints()[waypoint_index]
                solution = navigator.solve(position, waypoint["latitude"], waypoint["longitude"])
                if solution.arrived:
                    controller.stop()
                    waypoint_index += 1
                else:
                    controller.drive(*navigator.wheel_speeds(solution))
            if config.runtime.get("display", True) and not mock:
                import cv2
                cv2.imshow("Disaster Response Robot", annotated)
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break
    except KeyboardInterrupt:
        LOG.info("Operator requested shutdown")
    except Exception:
        LOG.exception("Fatal runtime error; requesting emergency stop")
        try:
            controller.emergency_stop()
        finally:
            raise
    finally:
        try:
            controller.stop()
        except Exception:
            LOG.exception("Unable to send final stop")
        camera.close()
        gps.close()
        controller.close()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", default="config/robot.example.yaml")
    parser.add_argument("--mock", action="store_true", help="use simulated hardware and disable display")
    parser.add_argument("--max-frames", type=int, default=0, help="0 runs until interrupted")
    args = parser.parse_args()
    config = RobotConfig.load(args.config)
    if args.mock:
        config.runtime["mock"] = True
        config.runtime["display"] = False
    logging.basicConfig(level=getattr(logging, config.runtime.get("log_level", "INFO").upper()), format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    run(config, args.max_frames)


if __name__ == "__main__":
    main()

