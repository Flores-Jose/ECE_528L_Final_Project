import pytest

from disaster_robot.protocol import decode, encode


def test_round_trip():
    assert decode(encode("DRIVE,25,-10,7")) == "DRIVE,25,-10,7"


def test_rejects_corruption():
    with pytest.raises(ValueError, match="checksum"):
        decode(b"STOP,4*FF\n")

