"""Shared, hardware-independent data models."""

from dataclasses import dataclass
from typing import Optional, Tuple


@dataclass(frozen=True)
class Detection:
    label: str
    confidence: float
    box: Tuple[int, int, int, int]

    @property
    def center(self) -> Tuple[float, float]:
        x1, y1, x2, y2 = self.box
        return ((x1 + x2) / 2.0, (y1 + y2) / 2.0)


@dataclass(frozen=True)
class Position:
    latitude: float
    longitude: float
    timestamp: float
    fix_status: int = 0


@dataclass(frozen=True)
class NavigationSolution:
    distance_m: float
    bearing_deg: float
    heading_deg: Optional[float]
    arrived: bool

