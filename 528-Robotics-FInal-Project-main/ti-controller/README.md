# TI-RSLK MSP432 firmware

The source targets MSP432P401R and uses TI DriverLib from the SimpleLink MSP432
SDK. Because SDK/compiler installation paths and CCS-generated project metadata
are machine-specific, this repository supplies sources, a target configuration,
and an Eclipse project marker rather than pretending to provide a tested managed
build.

In Code Composer Studio:

1. Install MSP432P4 support and a SimpleLink MSP432 SDK containing DriverLib.
2. Create/import a CCS project named `ece528_ti_rslk_controller` for
   MSP432P401R using the TI compiler available on the lab computer.
3. Add `src/*.c`, add `include/` to the compiler include path, and link DriverLib.
4. Select `targetConfigs/MSP432P401R.ccxml` and the LaunchPad XDS110 probe.
5. Confirm the clock, pin, timer, UART, servo pulse, and power assumptions in
   `docs/HARDWARE_CONFIGURATION.md` before flashing.

The firmware starts with motor sleep asserted, closes the door, uses nonblocking
payload timing, rejects out-of-range drive commands, stops motors on link timeout,
and latches ESTOP until a microcontroller reset.
