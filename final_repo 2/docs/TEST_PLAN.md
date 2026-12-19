# Verification plan

No physical-hardware or model-accuracy results are claimed in this repository.
Record dates, configuration revisions, raw observations, and pass/fail evidence
when each test is actually performed.

1. Run Python unit tests and a finite mock session on a development computer.
2. Build firmware in CCS with the installed SimpleLink MSP432 SDK; resolve all
   warnings before flashing.
3. With wheels raised and servos disconnected, verify safe startup, STOP, both
   motor polarities, PWM duty cycles, UART framing, and the one-second watchdog.
4. Power servos from a suitable external rail. Establish conservative pulse
   limits one servo at a time, then validate open/hold/close timing without a
   payload.
5. Use `candump` and the mock-disabled Python adapter to verify Here4 node traffic,
   Fix2 status, position units, stale-data stopping, and the chosen CAN bitrate.
6. Evaluate custom YOLO weights on a held-out, documented dataset. Report a
   confusion matrix and per-class precision/recall; tune thresholds from evidence.
7. Test duplicate detections, cooldown, obstacles, serial disconnection, GPS
   loss, camera failure, E-stop reset, and process termination.
8. Conduct a supervised low-speed waypoint test in a controlled, geofenced area.
   Do not deploy payloads toward people or animals during prototype validation.

