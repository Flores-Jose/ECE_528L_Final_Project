"""Payload delivery decision state machine with confirmation and cooldown."""

import enum
import math
import time
from dataclasses import dataclass
from typing import Dict, Iterable, Optional, Tuple

from .models import Detection


class DeliveryState(enum.Enum):
    NAVIGATING = "navigating"
    CONFIRMING = "confirming"
    INHIBITED = "inhibited"
    DELIVERING = "delivering"
    COOLDOWN = "cooldown"
    FAULT = "fault"


@dataclass
class Decision:
    state: DeliveryState
    stop: bool = False
    deliver: bool = False
    reason: str = ""


class DeliveryManager:
    def __init__(self, targets: Iterable[str], confirmation_frames: int = 3, cooldown_s: float = 120.0, duplicate_radius_pixels: float = 160.0):
        self.targets = {item.lower() for item in targets}
        self.confirmation_frames = max(1, confirmation_frames)
        self.cooldown_s = cooldown_s
        self.duplicate_radius_pixels = duplicate_radius_pixels
        self.state = DeliveryState.NAVIGATING
        self._candidate: Optional[Detection] = None
        self._count = 0
        self._deliveries: Dict[str, Tuple[float, Tuple[float, float]]] = {}

    def _duplicate(self, detection: Detection, now: float) -> bool:
        record = self._deliveries.get(detection.label)
        if record is None or now - record[0] >= self.cooldown_s:
            return False
        return math.dist(record[1], detection.center) <= self.duplicate_radius_pixels

    def update(self, detections: Iterable[Detection], safe: bool, armed: bool, now: Optional[float] = None) -> Decision:
        now = time.monotonic() if now is None else now
        target = next((d for d in detections if d.label.lower() in self.targets), None)
        if target is None:
            self._candidate, self._count = None, 0
            self.state = DeliveryState.NAVIGATING
            return Decision(self.state)
        if self._duplicate(target, now):
            self.state = DeliveryState.COOLDOWN
            # Ignore the already-served target so waypoint travel can resume.
            return Decision(self.state, reason="duplicate target in cooldown")
        same = self._candidate and self._candidate.label == target.label and math.dist(self._candidate.center, target.center) <= self.duplicate_radius_pixels
        self._count = self._count + 1 if same else 1
        self._candidate = target
        if self._count < self.confirmation_frames:
            self.state = DeliveryState.CONFIRMING
            return Decision(self.state, stop=True, reason="confirming target")
        if not armed or not safe:
            self.state = DeliveryState.INHIBITED
            return Decision(self.state, stop=True, reason="delivery not armed or conditions unsafe")
        self._deliveries[target.label] = (now, target.center)
        self._count = 0
        self.state = DeliveryState.DELIVERING
        return Decision(self.state, stop=True, deliver=True)
