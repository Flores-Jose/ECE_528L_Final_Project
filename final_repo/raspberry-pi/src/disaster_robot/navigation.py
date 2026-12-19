"""GPS waypoint geometry and conservative differential-drive guidance."""

from typing import Optional, Tuple

from .gps import course_over_ground_deg, haversine_m, initial_bearing_deg
from .models import NavigationSolution, Position


def signed_heading_error(target: float, heading: float) -> float:
    return (target - heading + 180.0) % 360.0 - 180.0


class WaypointNavigator:
    def __init__(self, arrival_radius_m: float = 2.5, cruise_percent: int = 35, turn_gain: float = 0.8):
        self.arrival_radius_m = arrival_radius_m
        self.cruise_percent = cruise_percent
        self.turn_gain = turn_gain
        self._previous: Optional[Position] = None

    def solve(self, position: Position, latitude: float, longitude: float) -> NavigationSolution:
        distance = haversine_m(position, latitude, longitude)
        bearing = initial_bearing_deg(position, latitude, longitude)
        heading = course_over_ground_deg(self._previous, position)
        self._previous = position
        return NavigationSolution(distance, bearing, heading, distance <= self.arrival_radius_m)

    def wheel_speeds(self, solution: NavigationSolution) -> Tuple[int, int]:
        if solution.arrived or solution.heading_deg is None:
            return (0, 0)
        correction = self.turn_gain * signed_heading_error(solution.bearing_deg, solution.heading_deg)
        correction = max(-self.cruise_percent, min(self.cruise_percent, correction))
        return (int(self.cruise_percent - correction), int(self.cruise_percent + correction))

