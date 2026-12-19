"""Ultralytics YOLOv8 inference and deterministic mock detection."""

from pathlib import Path
from typing import Iterable, List, Sequence, Tuple

import numpy as np

from .models import Detection


class YoloDetector:
    def __init__(self, weights: str, confidence: float, targets: Iterable[str]):
        if not Path(weights).is_file():
            raise FileNotFoundError(
                f"YOLO weights not found: {weights}. Supply custom weights with target classes."
            )
        from ultralytics import YOLO

        self._model = YOLO(weights)
        self._confidence = confidence
        self._targets = {label.lower() for label in targets}

    def detect(self, frame: np.ndarray) -> Tuple[List[Detection], np.ndarray]:
        result = self._model.predict(frame, conf=self._confidence, verbose=False)[0]
        found: List[Detection] = []
        for box in result.boxes:
            label = str(result.names[int(box.cls.item())]).lower()
            xyxy = tuple(int(v) for v in box.xyxy[0].tolist())
            found.append(Detection(label, float(box.conf.item()), xyxy))
        return found, result.plot()


class MockDetector:
    """Returns a scripted sequence; useful for tests and demonstrations."""

    def __init__(self, sequence: Sequence[Sequence[Detection]] = ()):
        self._sequence = list(sequence)
        self._index = 0

    def detect(self, frame: np.ndarray) -> Tuple[List[Detection], np.ndarray]:
        if not self._sequence:
            return [], frame.copy()
        detections = list(self._sequence[min(self._index, len(self._sequence) - 1)])
        self._index += 1
        return detections, frame.copy()
