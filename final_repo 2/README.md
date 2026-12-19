<div align="center">

# Autonomous Disaster Response & Intelligent Payload Delivery Robot

**Vision-Based Autonomous Robotics for Disaster Response and Wildlife Assistance**

**California State University, Northridge**  
ECE 528 — Robotics | Fall 2026  
Jose Flores and Erendira Miranda

![Raspberry Pi](https://img.shields.io/badge/Raspberry%20Pi-4-C51A4A?style=for-the-badge&logo=raspberrypi)
![TI](https://img.shields.io/badge/TI--RSLK-SimpleLink-CC0000?style=for-the-badge)
![C](https://img.shields.io/badge/Embedded-C-00599C?style=for-the-badge&logo=c)
![Python](https://img.shields.io/badge/Python-Computer%20Vision-3776AB?style=for-the-badge&logo=python)
![YOLO](https://img.shields.io/badge/Computer%20Vision-YOLOv8-009688?style=for-the-badge)
![GPS](https://img.shields.io/badge/Navigation-Here4%20GPS-22863A?style=for-the-badge)
![CAD](https://img.shields.io/badge/Mechanical%20Design-3D%20Printing-F57C00?style=for-the-badge)

</div>

---

## Project Overview

This project presents a mobile robotic platform designed to explore autonomous disaster response and wildlife assistance. It combines artificial intelligence, embedded control systems, GPS navigation, mechanical payload delivery, and renewable energy integration.

A Raspberry Pi 4 processes live imagery from a Raspberry Pi Camera Module 3 using YOLOv8. The perception system targets squirrels, ducks, fish, and turtles. Detection of a target animal is intended to initiate a payload delivery sequence through the Texas Instruments Robotics System Learning Kit (TI-RSLK).

The TI-RSLK SimpleLink MSP432 LaunchPad executes embedded C firmware responsible for low-level motion and actuator control. The Here4 GPS provides positioning for autonomous navigation, complemented by visual perception. A custom 3D-printed enclosure accommodates a top-mounted solar panel and a dual-servo payload delivery mechanism.

## Project Objectives

- Integrate YOLOv8-based wildlife detection with embedded robotic control.
- Establish communication between the Raspberry Pi 4 and TI-RSLK controller.
- Develop GPS-guided autonomous navigation with vision-assisted environmental awareness.
- Implement embedded C control for differential-drive locomotion and payload actuation.
- Design a dual-servo payload delivery mechanism and custom 3D-printed enclosure.
- Explore supplemental solar energy integration for field robotics.

## System Architecture

```mermaid
flowchart TD
    CAM[Pi Camera Module 3] --> PI[Raspberry Pi 4]
    PI --> YOLO[YOLOv8 Object Detection]
    GPS[Here4 GPS] --> NAV[Navigation Logic]
    YOLO --> NAV
    YOLO --> DET[Wildlife Detection]
    DET --> PAY[Payload Delivery Decision]
    NAV --> TI[TI-RSLK SimpleLink MSP432]
    PAY --> TI
    TI --> MOTOR[Motor Control - Embedded C]
    TI --> SERVO[Payload Control - Embedded C]
    MOTOR --> L[Left Drive Motor]
    MOTOR --> R[Right Drive Motor]
    SERVO --> S1[Servo 1]
    SERVO --> S2[Servo 2]
    classDef pi fill:#a61945,color:#fff,stroke:#d54b72
    classDef ti fill:#a82020,color:#fff,stroke:#e65c5c
    classDef gps fill:#176b45,color:#fff,stroke:#45a779
    class PI,YOLO,DET pi
    class TI,MOTOR,SERVO ti
    class GPS,NAV gps
```

The diagram represents the intended logical architecture, not a verified electrical wiring diagram. High-level perception and navigation are separated from low-level embedded control.

## Interfaces and Peripherals Used

| Component | Function |
|---|---|
| TI-RSLK SimpleLink MSP432 LaunchPad | Embedded motion and actuator control |
| Raspberry Pi 4 | High-level perception and decision processing |
| Raspberry Pi Camera Module 3 | Live environmental imagery |
| Here4 GPS | Positioning for waypoint navigation |
| Two DC drive motors | Differential-drive locomotion |
| Two servo motors | Payload door and delivery mechanism |
| Solar panel | Intended supplemental energy integration |
| Custom 3D-printed enclosure | Mechanical housing and component mounting |

## Software Implementation

### Computer Vision — Raspberry Pi 4

The vision subsystem uses YOLOv8 to process camera frames and identify target wildlife. Detection outputs include class labels, bounding boxes, and confidence scores. Target-specific model weights are required because the standard COCO-pretrained YOLOv8 model does not contain dedicated classes for these four animals.

| Target class | Intended system response |
|---|---|
| Squirrel | Evaluate payload delivery conditions |
| Duck | Evaluate payload delivery conditions |
| Fish | Evaluate payload delivery conditions |
| Turtle | Evaluate payload delivery conditions |

### Autonomous Navigation — Here4 GPS

The navigation design combines GPS positioning with visual perception to support waypoint-based movement. GPS supplies position information; navigation logic must calculate waypoint distance and bearing, obtain a suitable heading estimate, and generate motion commands for the TI-RSLK. YOLOv8 contributes environmental awareness but is not a standalone navigation controller.

The Here4 DroneCAN connection requires a compatible interface and driver. The exact integration and heading source must be documented with the source code.

### Embedded Control — TI-RSLK

The SimpleLink MSP432 controller runs embedded C firmware for motor and servo control. The control architecture includes differential-drive movement, PWM-based actuator control, command handling, and coordination with the Raspberry Pi. Communication-loss stopping and safe startup are recommended safety requirements.

### Intelligent Payload Delivery

The dual-servo mechanism is designed to release small assistance payloads when target wildlife is detected. The following is the intended operational sequence, including recommended safety interlocks.

```mermaid
flowchart TD
    A[Capture camera frame] --> B[YOLOv8 inference]
    B --> C{Target animal detected?}
    C -- No --> D[Continue navigation when safe]
    C -- Yes --> E[Stop robot]
    E --> F{Safe delivery conditions confirmed?}
    F -- No --> G[Hold position / inhibit release]
    F -- Yes --> H[Activate dual-servo mechanism]
    H --> I[Close payload door]
    I --> J[Resume mission when safe]
    D --> A
    J --> A
```

Delivery should be supervised during prototype testing, with no release toward animals or people and no entry into water or hazardous terrain.

## Mechanical Design & Solar Integration

The custom 3D-printed enclosure houses the electronic components and provides mounting provisions for the solar panel and payload mechanism. The two servos operate the mechanical delivery assembly. Solar integration explores supplemental renewable energy for mobile robotics; charging performance and operating endurance have not been established in this documentation.

## Repository Organization

The original planned directory structure is shown below. The implemented
software baseline and its current directories are listed later in this README;
CAD and project imagery have not yet been supplied.

```text
528-Robotics-FInal-Project/
├── raspberry-pi/       # Vision, GPS navigation and communication
├── ti-controller/      # Embedded C firmware and CCS project files
├── cad/                # 3D printing and mechanical design files
├── docs/               # Report, wiring and technical diagrams
├── images/             # Prototype photographs
├── tests/              # Software and integration tests
└── README.md
```

## Installation & Setup

Clone the repository:

```bash
git clone https://github.com/Flores-Jose/ECE_528L_Final_Project.git
cd ECE_528L_Final_Project
```

### Raspberry Pi Setup

1. Configure Raspberry Pi OS and connect Camera Module 3.
2. Verify camera operation using the supported Raspberry Pi camera software.
3. Install the Python dependencies specified by the uploaded application (such as Picamera2, Ultralytics and OpenCV, as applicable).
4. Configure the custom YOLOv8 model weights and target class mapping.
5. Configure the Here4 GPS interface and the communication link to the TI controller.
6. Run the documented Python entry point, initially with actuation disabled.

### TI-RSLK Setup

1. Install Texas Instruments Code Composer Studio and the appropriate SimpleLink MSP432 SDK or course-provided TI-RSLK libraries.
2. Import the embedded C project and select the matching LaunchPad target.
3. Verify motor and servo pin assignments, timer allocation, and communication settings.
4. Build and flash the firmware using the LaunchPad debugger.
5. Verify motor and servo operation independently before integrated testing.

> Exact build commands, dependency versions, model weights, communication protocol, GPS adapter, and wiring must be supplied with the actual implementation. Use an appropriate external power supply for motors and servos and verify voltage compatibility before connecting hardware.

## Verification and Testing

| Test | Validation objective |
|---|---|
| Wildlife detection | Evaluate recognition of squirrels, ducks, fish and turtles |
| Camera processing | Verify image acquisition and inference |
| GPS navigation | Verify position updates and waypoint tracking |
| Board communication | Verify command exchange between Raspberry Pi and MSP432 |
| Embedded motor control | Verify movement and stopping behavior |
| Payload mechanism | Verify controlled opening and closing of the servo-operated door |
| Safety interlocks | Verify stopping and release inhibition under fault conditions |
| Mechanical integration | Verify enclosure fit and component mounting |
| Power system | Verify electrical compatibility and solar integration |

These are validation objectives, not reported experimental results. Replace or supplement them with the actual observations and measured performance from the final demonstration.

## Project Demonstration (Video Links)

Add the YouTube demonstration link here before submitting to Canvas. The video
should show the inputs, outputs, and expected behavior of the complete system.

## Conclusion

This project combines Raspberry Pi-based perception and navigation with an
MSP432 embedded controller for mobile robot actuation and payload control. The
repository contains the software architecture, controller firmware, setup
documentation, and test structure needed to demonstrate the integrated system.
The final conclusion should be updated with the measured results and lessons
learned from the project demonstration.

## Future Improvements

- Expand wildlife training datasets and evaluate detection accuracy.
- Improve obstacle avoidance, localization, and navigation robustness.
- Add remote monitoring, telemetry, and manual override capabilities.
- Optimize solar charging and battery management.
- Improve environmental protection for field deployment.

## References

- [Raspberry Pi Documentation](https://www.raspberrypi.com/documentation/)
- [Texas Instruments Robotics System Learning Kit](https://www.ti.com/tool/TI-RSLK)
- [Code Composer Studio](https://www.ti.com/tool/CCSTUDIO)
- [Ultralytics YOLOv8 Documentation](https://docs.ultralytics.com/models/yolov8/)
- [CubePilot Documentation](https://docs.cubepilot.org/)
- [DroneCAN Documentation](https://dronecan.github.io/)

Supplement these resources with the exact libraries, datasets, model weights, and technical references used in the implementation.

## Authors

**Jose Flores and Erendira Miranda**  
California State University, Northridge  
ECE 528 — Robotics | Fall 2026

## Final Submission Materials

### Presentation Slides

Place the final presentation PDF or PowerPoint file in the `presentation/` folder.

### Images and Diagrams

Place prototype photographs, wiring diagrams, architecture diagrams, and other
project images in the `images/` folder.

---

<div align="center">

**Robotics for Humanitarian Assistance, Wildlife Support & Disaster Response**

</div>

## Implemented Repository Baseline

The repository now includes a conservative, modular reference implementation.
It is a development baseline, not a claim that the assembled robot or custom
model has passed field validation.

```text
raspberry-pi/
├── config/robot.example.yaml
├── src/disaster_robot/       # Camera, YOLO, Here4, navigation, protocol, state machine
├── tests/                    # Hardware-independent unit tests
├── pyproject.toml
└── requirements.txt
ti-controller/
├── include/                  # Board configuration and module interfaces
├── src/                      # Motor, servo, UART, payload, and safety firmware
└── targetConfigs/            # MSP432P401R/XDS110 target configuration
docs/
├── COMMUNICATION_PROTOCOL.md
├── HARDWARE_CONFIGURATION.md
└── TEST_PLAN.md
```

### Quick software-only check

```bash
cd raspberry-pi
python3 -m venv .venv
source .venv/bin/activate
pip install -e '.[test]'
pytest
disaster-robot --config config/robot.example.yaml --mock --max-frames 20
```

The mock mode opens no camera, CAN, UART, motor, or servo device. For Raspberry
Pi OS, install Picamera2 using the OS package and create the virtual environment
with `--system-site-packages`; see `raspberry-pi/README.md`.

### Safety and configuration status

Payload delivery is disabled by default (`delivery.armed: false`). Before changing
it, provide custom YOLO weights, set real waypoints, verify the Here4 CAN hardware
and firmware bitrate, calibrate motor polarity and both servo limits, validate a
heading source, and complete the documented supervised test plan. The Here4 is a
DroneCAN device and cannot be connected directly to Raspberry Pi UART or bare GPIO.
