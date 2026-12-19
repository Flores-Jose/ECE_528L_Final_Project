[README.md](https://github.com/user-attachments/files/36580047/README.md)
# Autonomous Disaster Response & Intelligent Payload Delivery Robot

**ECE 528L - Robotics and Embedded Systems**  
California State University, Northridge  
**Team:** Jose Flores and Erendira Miranda

## Project Overview

This project develops a mobile robotic platform for autonomous disaster-response and wildlife-assistance applications. The system combines computer vision, GPS navigation, embedded motor control, and a servo-operated payload mechanism.

The Raspberry Pi 4 processes camera images using YOLOv8 and communicates high-level commands to a TI-RSLK SimpleLink MSP432 LaunchPad. The MSP432 controls the robot's drive motors and payload servos. A Here4 GPS provides positioning information for navigation.

### Project Goals

- Detect target wildlife using a Raspberry Pi camera and YOLOv8.
- Navigate using GPS and high-level decision logic.
- Control differential-drive motors with the MSP432.
- Operate a dual-servo payload delivery mechanism.
- Integrate the Raspberry Pi and TI-RSLK into one robotic system.

## System Architecture

```mermaid
flowchart TD
    Camera[Pi Camera Module 3] --> Pi[Raspberry Pi 4]
    GPS[Here4 GPS] --> Pi
    Pi --> Vision[YOLOv8 Detection]
    Vision --> Decision[Navigation and Payload Decisions]
    Decision --> MSP432[TI-RSLK MSP432]
    MSP432 --> Motors[Drive Motors]
    MSP432 --> Servos[Payload Servos]
```

The Raspberry Pi performs high-level perception, navigation, and decision-making. The MSP432 performs low-level real-time motor and servo control.

## Interfaces and Peripherals Used

| Component | Function |
|---|---|
| TI-RSLK SimpleLink MSP432 LaunchPad | Embedded motor, servo, and command control |
| Raspberry Pi 4 | Computer vision, navigation logic, and communication |
| Raspberry Pi Camera Module 3 | Live image capture |
| Here4 GPS | Positioning and waypoint navigation |
| Two DC drive motors | Differential-drive locomotion |
| Two servo motors | Payload door and delivery mechanism |
| Custom 3D-printed enclosure | Component mounting and mechanical protection |
| Solar panel | Supplemental energy integration |

### Pin and Connection Table

| Component | Signal | Board Pin | Purpose |
|---|---|---|---|
| TI-RSLK motor driver | Left and right motor outputs | TI-RSLK motor-driver outputs | Differential-drive movement |
| Payload servo 1 | PWM | TI-RSLK servo output 1 | Left payload compartment |
| Payload servo 2 | PWM | TI-RSLK servo output 2 | Right payload compartment |
| Raspberry Pi | UART TX, physical pin 8 / GPIO14 | MSP432 J1.3, P3.2 / UCA2RXD | Command transmission |
| Raspberry Pi | UART RX, physical pin 10 / GPIO15 | MSP432 J1.4, P3.3 / UCA2TXD | Command reception |
| Raspberry Pi | Ground, physical pin 6 | MSP432 J3.22 / GND | Common ground |
| Here4 GPS | DroneCAN | GPS interface | Position data |

The Raspberry Pi 3.3 V and 5 V pins are not connected to power the MSP432 or motor system. The boards use separate, compatible power sources.

## Verification and Testing

Testing was organized into hardware, software, and integrated-system tests.

| Test | Expected Result | Actual Result |
|---|---|---|
| Camera image acquisition | Camera provides usable frames | Passed. The Raspberry Pi Camera Module 3 captured the test images used by the detection pipeline. |
| Wildlife detection | YOLOv8 identifies the target class | Passed. The custom model produced detections for the wildlife classes used in testing, including turtles, squirrels, and ducks. |
| Raspberry Pi to MSP432 communication | Commands are exchanged correctly | Passed. UART communication transferred movement and payload commands from the Raspberry Pi to the MSP432. |
| Motor control | Robot moves and stops as commanded | Passed. The robot successfully drove during the demonstration. |
| Servo control | Payload mechanism opens and closes correctly | Passed. The payload door opened and closed through servo control during the demonstration. |
| GPS/navigation | Position and waypoint data are received | Passed at the software-integration level. GPS position data and waypoint calculations were included in the navigation subsystem. |
| Integrated demonstration | Complete system performs the expected behavior | Passed for the demonstrated functions. The driving and payload-door demonstrations show the robot and dispensing mechanism operating as intended. |

### Testing Strategy

- Test each sensor and actuator independently.
- Verify Raspberry Pi software using software-only or mock mode when hardware is unavailable.
- Test communication between the Raspberry Pi and MSP432.
- Test motor and servo behavior before integrated operation.
- Perform a supervised full-system demonstration.

## Project Demonstration (Video Links)

- [Payload Door Demonstration](https://youtube.com/shorts/XQ3l2UGB6SM?feature=share) - Shows the servo-controlled payload door opening and closing.
- [Robot Driving Demonstration](https://youtu.be/B6_Z-KTFFHw) - Shows the robot driving under embedded motor control.

The demonstration should show the system inputs, outputs, and expected behavior.

## Presentation Slides

- [Final Project Presentation](528-Robotics-FInal-Project-main/presentation/Disant.pdf)

### Slide Gallery

<table>
<tr>
<td><img src="528-Robotics-FInal-Project-main/images/slides/slide-01.png" width="260"></td>
<td><img src="528-Robotics-FInal-Project-main/images/slides/slide-02.png" width="260"></td>
<td><img src="528-Robotics-FInal-Project-main/images/slides/slide-03.png" width="260"></td>
</tr>
<tr>
<td><img src="528-Robotics-FInal-Project-main/images/slides/slide-04.png" width="260"></td>
<td><img src="528-Robotics-FInal-Project-main/images/slides/slide-05.png" width="260"></td>
<td><img src="528-Robotics-FInal-Project-main/images/slides/slide-06.png" width="260"></td>
</tr>
<tr>
<td><img src="528-Robotics-FInal-Project-main/images/slides/slide-07.png" width="260"></td>
<td><img src="528-Robotics-FInal-Project-main/images/slides/slide-08.png" width="260"></td>
<td><img src="528-Robotics-FInal-Project-main/images/slides/slide-09.png" width="260"></td>
</tr>
<tr>
<td><img src="528-Robotics-FInal-Project-main/images/slides/slide-10.png" width="260"></td>
<td><img src="528-Robotics-FInal-Project-main/images/slides/slide-11.png" width="260"></td>
<td><img src="528-Robotics-FInal-Project-main/images/slides/slide-12.png" width="260"></td>
</tr>
<tr>
<td><img src="528-Robotics-FInal-Project-main/images/slides/slide-13.png" width="260"></td>
<td><img src="528-Robotics-FInal-Project-main/images/slides/slide-15.png" width="260"></td>
<td></td>
</tr>
</table>

## Conclusion

This project successfully combined Raspberry Pi computer vision and navigation with MSP432 embedded control for a mobile robotic platform. The Raspberry Pi Camera Module 3 supplied image data to the YOLO detection pipeline, while the MSP432 handled motor and servo control through UART commands. The robot successfully demonstrated driving, and the payload-door demonstration confirmed that the servo mechanism could open and close as intended.

The project also established a working system architecture for wildlife recognition, command communication, state-based decision-making, and selective payload distribution. The main challenges were integrating the Raspberry Pi software with the microcontroller hardware, coordinating the UART command path, and packaging the mechanical payload system into the robot enclosure. The completed demonstrations and test results show that the major hardware and software functions operated successfully.

## Repository Organization

```text
528-Robotics-FInal-Project-main/
├── raspberry-pi/       # Vision, GPS, navigation, and communication software
├── ti-controller/      # MSP432 embedded C firmware
├── docs/               # Protocol, hardware, and testing documentation
├── images/             # Project photographs and diagrams
├── presentation/       # Final presentation PDF or PowerPoint
├── demos/              # Recorded project demonstrations
└── README.md
```

## Setup

### Raspberry Pi

1. Configure Raspberry Pi OS and connect the Camera Module 3.
2. Install the required Python dependencies.
3. Configure the YOLOv8 model weights and target classes.
4. Configure the GPS and communication interface.
5. Run the documented Raspberry Pi entry point with actuation disabled first.

### TI-RSLK MSP432

1. Install Code Composer Studio and the required MSP432 libraries.
2. Import the project from `ti-controller/`.
3. Verify the motor, servo, timer, and communication settings.
4. Build and flash the firmware to the LaunchPad.
5. Test the motors and servos independently before integrated testing.

## Safety Notes

Operate the payload mechanism only during supervised testing. Do not release payloads toward people or animals. Verify power, wiring, motor polarity, servo limits, and communication-loss stopping behavior before operating the complete robot.

## Authors

Jose Flores and Erendira Miranda  
California State University, Northridge  
ECE 528L - Robotics and Embedded Systems
