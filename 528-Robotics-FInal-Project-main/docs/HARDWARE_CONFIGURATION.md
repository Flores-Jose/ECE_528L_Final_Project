# Hardware configuration and unresolved integration items

This document separates verified interface facts from project-specific values
that must be measured on the assembled robot.

## Verified reference assignments

The TI-RSLK MAX user guide assigns P5.4/P5.5 to left/right direction,
P3.7/P3.6 to left/right driver sleep, and P2.7/P2.6 to left/right PWM. The
MSP432P401R datasheet maps P2.7/P2.6 to Timer_A0.4/Timer_A0.3. The firmware runs
Timer_A0 from a 12 MHz SMCLK with a 600-count period (20 kHz).

The payload design uses **custom wiring** on P5.6 (Timer_A2.1) and P5.7
(Timer_A2.2), with Timer_A2 divided to 3 MHz and a 60,000-count period (50 Hz).
P5.7 is exposed as the RSLK gripper-servo signal; P5.6 must be routed to the
second servo and cannot simultaneously be used as the optional CC3100 UART CTS.
P2.4 is not used for a servo because it shares Timer_A0 with the two 20 kHz motor
PWM outputs and therefore cannot independently generate a 50 Hz servo period.

## Here4 interface

Here4 is a DroneCAN GNSS, not a plug-in UART NMEA receiver. Direct Raspberry Pi
integration requires all of the following:

- a Linux-supported CAN controller (for example an SPI CAN controller or USB-CAN),
- a 3.3 V-compatible CAN transceiver, CAN-H/CAN-L twisted pair, common ground,
  correct Here4 supply, and 120-ohm termination at each end of the bus,
- a configured SocketCAN interface named `can0`, and
- the Python `dronecan` package to receive `uavcan.equipment.gnss.Fix2`.

Example OS configuration (replace bitrate if required by the installed Here4
firmware and CAN adapter):

```bash
sudo ip link set can0 up type can bitrate 1000000
candump can0
```

The currently published Here4 manual describes DroneCAN and lists an 8 Mbit/s
communication rate, while common Classic CAN controllers and deployments use
1 Mbit/s. **Confirm the exact Here4 firmware, supported CAN mode/bitrate, cable
port, and adapter before applying either value.** The repository does not make
that electrical decision automatically. An alternative architecture is to
connect Here4 to a supported autopilot and receive positions from that autopilot;
that bridge is not implemented here.

The Here4 position stream does not give the stationary chassis yaw required by
the simple navigator. The software derives course over ground only after at
least 0.5 m of travel and otherwise commands zero speed. For practical starts,
turns in place, and low-speed operation, add and calibrate a chassis-mounted
magnetometer/IMU or obtain a validated heading from an autopilot.

## Values that still require the physical robot

- Servo power supply, measured current, linkage travel, safe pulse limits, and
  the four open/closed pulse constants in `board_config.h`.
- Motor polarity, wheel diameter, track width, encoder availability, and closed-
  loop speed calibration. A percent PWM command is not a ground-speed guarantee.
- Raspberry Pi serial device name and whether optional radio modules occupy
  MSP432 P3.2/P3.3.
- Here4 cable pinout, active CAN port, firmware, bitrate, termination, and power.
- Custom YOLO weights, class indices, dataset provenance, validation metrics,
  obstacle classes, and confidence/area thresholds.
- Actual waypoints, geofence, terrain clearance, delivery safety policy, and
  legal/ethical approval for operating around people or wildlife.

Do not power motors or servos from a GPIO pin. Use suitable external supplies,
share the required logic ground, and test with wheels raised and the payload
removed before field operation.

## Primary references

- [TI-RSLK MAX User Guide](https://www.ti.com/lit/ml/sekp166/sekp166.pdf)
- [MSP432P401R datasheet](https://www.ti.com/lit/ds/symlink/msp432p401r.pdf)
- [CubePilot Here4 manual](https://docs.cubepilot.org/user-guides/here-4/here-4-manual)
- [PX4 Here4 DroneCAN guide](https://docs.px4.io/main/en/dronecan/cubepilot_here4)
- [DroneCAN GNSS Fix2 data type](https://dronecan.github.io/Specification/7._List_of_standard_data_types/)

