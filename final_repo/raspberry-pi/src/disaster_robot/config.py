"""Configuration loading with explicit defaults and basic validation."""

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List

import yaml


@dataclass
class RobotConfig:
    camera: Dict[str, Any] = field(default_factory=dict)
    detector: Dict[str, Any] = field(default_factory=dict)
    gps: Dict[str, Any] = field(default_factory=dict)
    controller: Dict[str, Any] = field(default_factory=dict)
    navigation: Dict[str, Any] = field(default_factory=dict)
    delivery: Dict[str, Any] = field(default_factory=dict)
    runtime: Dict[str, Any] = field(default_factory=dict)

    @classmethod
    def load(cls, path: str) -> "RobotConfig":
        raw = yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}
        cfg = cls(**{name: raw.get(name, {}) for name in cls.__dataclass_fields__})
        confidence = float(cfg.detector.get("confidence", 0.6))
        if not 0.0 <= confidence <= 1.0:
            raise ValueError("detector.confidence must be between 0 and 1")
        if not isinstance(cfg.navigation.get("waypoints", []), list):
            raise ValueError("navigation.waypoints must be a list")
        return cfg

    def waypoints(self) -> List[Dict[str, float]]:
        return self.navigation.get("waypoints", [])

