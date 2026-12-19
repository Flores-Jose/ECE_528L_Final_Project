[README.md](https://github.com/user-attachments/files/36578299/README.md)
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

Replace the entries below with the exact pins used in the final hardware build.

| Component | Signal | Board Pin | Purpose |
|---|---|---|---|
| Drive motor controller | Left motor control | **ADD PIN** | Left motor movement |
| Drive motor controller | Right motor control | **ADD PIN** | Right motor movement |
| Servo 1 | PWM | **ADD PIN** | Payload mechanism |
| Servo 2 | PWM | **ADD PIN** | Payload mechanism |
| Raspberry Pi / MSP432 | Communication TX | **ADD PIN** | Command transmission |
| Raspberry Pi / MSP432 | Communication RX | **ADD PIN** | Command reception |
| Here4 GPS | DroneCAN connection | **ADD INTERFACE** | GPS data |

## Verification and Testing

Testing was organized into hardware, software, and integrated-system tests.

| Test | Expected Result | Actual Result |
|---|---|---|
| Camera image acquisition | Camera provides usable frames | **ADD RESULT** |
| Wildlife detection | YOLOv8 identifies the target class | **ADD RESULT** |
| Raspberry Pi to MSP432 communication | Commands are exchanged correctly | **ADD RESULT** |
| Motor control | Robot moves and stops as commanded | **ADD RESULT** |
| Servo control | Payload mechanism opens and closes correctly | **ADD RESULT** |
| GPS/navigation | Position and waypoint data are received | **ADD RESULT** |
| Integrated demonstration | Complete system performs the expected behavior | **ADD RESULT** |

### Testing Strategy

- Test each sensor and actuator independently.
- Verify Raspberry Pi software using software-only or mock mode when hardware is unavailable.
- Test communication between the Raspberry Pi and MSP432.
- Test motor and servo behavior before integrated operation.
- Perform a supervised full-system demonstration.

## Project Demonstration (Video Links)

Add the uploaded video links or repository paths below:

- [Demo Video 1](final_repo%202/demos/Boomerang_Photos%202.MP4) - **ADD DESCRIPTION**
- [Demo Video 2](final_repo%202/demos/IMG_0021.MOV) - **ADD DESCRIPTION**

The demonstration should show the system inputs, outputs, and expected behavior.

## Presentation Slides

- [Final Project Presentation](final_repo%202/presentation/Disant.pdf)

## Conclusion

This project combines Raspberry Pi computer vision and navigation with MSP432 embedded control for a mobile robotic platform. The system architecture, embedded firmware, computer-vision software, mechanical design, and testing plan are included in this repository.

The final conclusion should be updated with the measured demonstration results, limitations, challenges, and lessons learned.

## Repository Organization

```text
final_repo 2/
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
