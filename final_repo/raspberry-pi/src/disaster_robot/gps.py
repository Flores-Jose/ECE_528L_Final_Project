"""Here4 DroneCAN and mock GPS adapters.

The Here4 publishes DroneCAN ``uavcan.equipment.gnss.Fix2`` messages. A Raspberry
Pi therefore requires a Linux SocketCAN interface backed by a CAN controller and
3.3-V CAN transceiver; the Pi GPIO header is not a CAN bus.
"""

import math
import time
from abc import ABC, abstractmethod
from collections import deque
from typing import Deque, Iterable, Optional

from .models import Position


class GPS(ABC):
    @abstractmethod
    def read(self) -> Optional[Position]:
        pass

    def close(self) -> None:
        pass


class Here4DroneCAN(GPS):
    def __init__(self, interface: str = "can0", node_id: int = 120):
        try:
            import dronecan
        except ImportError as exc:
            raise RuntimeError("Install the 'dronecan' extra to use Here4") from exc
        self._dronecan = dronecan
        self._latest: Optional[Position] = None
        # SocketCAN bitrate and termination are configured at OS/hardware level.
        self._node = dronecan.make_node(interface, node_id=node_id)
        self._handler = self._node.add_handler(
            dronecan.uavcan.equipment.gnss.Fix2, self._on_fix
        )

    def _on_fix(self, event) -> None:
        msg = event.message
        # DroneCAN Fix2 latitude/longitude are signed degrees * 1e8.
        self._latest = Position(
            latitude=float(msg.latitude_deg_1e8) / 1e8,
            longitude=float(msg.longitude_deg_1e8) / 1e8,
            timestamp=time.monotonic(),
            fix_status=int(msg.status),
        )

    def read(self) -> Optional[Position]:
        self._node.spin(timeout=0.01)
        return self._latest

    def close(self) -> None:
        self._handler.remove()
        self._node.close()


class MockGPS(GPS):
    def __init__(self, positions: Iterable[Position]):
        self._positions: Deque[Position] = deque(positions)
        self._latest: Optional[Position] = None

    def read(self) -> Optional[Position]:
        if self._positions:
            item = self._positions.popleft()
            self._latest = Position(
                item.latitude, item.longitude, time.monotonic(), item.fix_status
            )
        return self._latest


def haversine_m(a: Position, latitude: float, longitude: float) -> float:
    radius_m = 6_371_000.0
    lat1, lat2 = math.radians(a.latitude), math.radians(latitude)
    dlat = lat2 - lat1
    dlon = math.radians(longitude - a.longitude)
    h = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    return 2 * radius_m * math.asin(math.sqrt(h))


def initial_bearing_deg(a: Position, latitude: float, longitude: float) -> float:
    lat1, lat2 = math.radians(a.latitude), math.radians(latitude)
    dlon = math.radians(longitude - a.longitude)
    y = math.sin(dlon) * math.cos(lat2)
    x = math.cos(lat1) * math.sin(lat2) - math.sin(lat1) * math.cos(lat2) * math.cos(dlon)
    return (math.degrees(math.atan2(y, x)) + 360.0) % 360.0


def course_over_ground_deg(previous: Optional[Position], current: Position, minimum_m: float = 0.5) -> Optional[float]:
    if previous is None or haversine_m(previous, current.latitude, current.longitude) < minimum_m:
        return None
    return initial_bearing_deg(previous, current.latitude, current.longitude)

