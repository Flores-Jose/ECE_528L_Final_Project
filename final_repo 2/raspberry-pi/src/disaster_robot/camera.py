"""Camera adapters for Raspberry Pi Camera Module 3 and desktop tests."""

from abc import ABC, abstractmethod
from typing import Any

import numpy as np


class Camera(ABC):
    @abstractmethod
    def capture(self) -> np.ndarray:
        """Return a BGR image."""

    def close(self) -> None:
        pass


class PiCamera3(Camera):
    def __init__(self, width: int = 1280, height: int = 720, fps: int = 15):
        try:
            from picamera2 import Picamera2
        except ImportError as exc:
            raise RuntimeError("Picamera2 is required on Raspberry Pi OS") from exc
        self._camera = Picamera2()
        config = self._camera.create_video_configuration(
            main={"size": (width, height), "format": "RGB888"},
            controls={"FrameRate": fps},
        )
        self._camera.configure(config)
        self._camera.start()

    def capture(self) -> np.ndarray:
        # Picamera2 RGB888 arrays are converted because OpenCV expects BGR.
        return self._camera.capture_array()[:, :, ::-1].copy()

    def close(self) -> None:
        self._camera.stop()
        self._camera.close()


class MockCamera(Camera):
    def __init__(self, width: int = 640, height: int = 480):
        self._frame = np.zeros((height, width, 3), dtype=np.uint8)

    def capture(self) -> np.ndarray:
        return self._frame.copy()

