from disaster_robot.gps import haversine_m, initial_bearing_deg
from disaster_robot.models import NavigationSolution, Position
from disaster_robot.navigation import WaypointNavigator, signed_heading_error


def test_distance_and_bearing_are_reasonable():
    origin = Position(34.0, -118.0, 0.0)
    assert 1100 < haversine_m(origin, 34.01, -118.0) < 1120
    assert initial_bearing_deg(origin, 34.01, -118.0) == 0.0


def test_heading_error_wraps():
    assert signed_heading_error(5, 355) == 10


def test_missing_heading_stops():
    nav = WaypointNavigator()
    assert nav.wheel_speeds(NavigationSolution(10, 90, None, False)) == (0, 0)

