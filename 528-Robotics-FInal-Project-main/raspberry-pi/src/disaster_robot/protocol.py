"""Framed ASCII protocol shared conceptually with the MSP432 firmware."""

import logging
import threading
from typing import Optional, Tuple

LOG = logging.getLogger(__name__)


def checksum(payload: str) -> int:
    value = 0
    for byte in payload.encode("ascii"):
        value ^= byte
    return value


def encode(payload: str) -> bytes:
    return f"{payload}*{checksum(payload):02X}\n".encode("ascii")


def decode(frame: bytes) -> str:
    text = frame.decode("ascii").strip()
    payload, separator, supplied = text.rpartition("*")
    if separator != "*" or len(supplied) != 2:
        raise ValueError("invalid frame format")
    if checksum(payload) != int(supplied, 16):
        raise ValueError("checksum mismatch")
    return payload


class RobotController:
    def drive(self, left_percent: int, right_percent: int) -> None:
        raise NotImplementedError

    def stop(self) -> None:
        raise NotImplementedError

    def deliver(self) -> None:
        raise NotImplementedError

    def emergency_stop(self) -> None:
        raise NotImplementedError

    def close(self) -> None:
        pass


class SerialController(RobotController):
    def __init__(self, port: str, baud: int = 115200, ack_timeout_s: float = 0.5):
        import serial

        self._serial = serial.Serial(port, baud, timeout=ack_timeout_s)
        self._sequence = 0
        self._lock = threading.Lock()

    def _request(self, command: str) -> str:
        with self._lock:
            self._sequence = (self._sequence + 1) & 0xFFFF
            sequence = self._sequence
            self._serial.write(encode(f"{command},{sequence}"))
            response = decode(self._serial.readline())
            parts = response.split(",")
            if len(parts) < 2 or parts[0] != "ACK" or int(parts[1]) != sequence:
                raise RuntimeError(f"controller rejected {command}: {response}")
            return response

    def drive(self, left_percent: int, right_percent: int) -> None:
        left = max(-100, min(100, int(left_percent)))
        right = max(-100, min(100, int(right_percent)))
        self._request(f"DRIVE,{left},{right}")

    def stop(self) -> None:
        self._request("STOP")

    def deliver(self) -> None:
        self._request("DELIVER")

    def emergency_stop(self) -> None:
        self._request("ESTOP")

    def close(self) -> None:
        self._serial.close()


class MockController(RobotController):
    def __init__(self):
        self.commands = []

    def drive(self, left_percent: int, right_percent: int) -> None:
        self.commands.append(("DRIVE", left_percent, right_percent))

    def stop(self) -> None:
        self.commands.append(("STOP",))

    def deliver(self) -> None:
        self.commands.append(("DELIVER",))

    def emergency_stop(self) -> None:
        self.commands.append(("ESTOP",))

