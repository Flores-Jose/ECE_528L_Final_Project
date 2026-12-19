# Raspberry Pi ↔ MSP432 communication protocol

## Electrical link

The reference firmware uses MSP432 eUSCI_A2 at 115200 baud, 8 data bits, no
parity, one stop bit. P3.2 is MSP432 RX and P3.3 is MSP432 TX. Connect TX to RX,
RX to TX, and grounds together. Both ends are **3.3 V logic**; do not connect an
RS-232 voltage-level port. These pins share RSLK header functions associated
with optional CC2650/CC3100 hardware, which must be disconnected or disabled.

## Frame

Each ASCII line is `<payload>*<XX>\n`, where `XX` is the two-digit uppercase
hexadecimal XOR of every ASCII byte in `payload`. Maximum firmware line length
is 79 bytes. A monotonically increasing unsigned 16-bit sequence number allows
the MSP432 to acknowledge a retransmission without repeating a delivery.

Commands:

| Payload | Meaning |
|---|---|
| `DRIVE,<left>,<right>,<seq>` | Signed wheel commands from -100 to +100 percent |
| `STOP,<seq>` | Immediately disable both motor drivers |
| `DELIVER,<seq>` | Stop and begin the nonblocking open/hold/close sequence |
| `ESTOP,<seq>` | Stop and latch the software emergency stop |
| `PING,<seq>` | Link-health request |

Responses are `ACK,<seq>,<state>` or `ERR,<seq>,<reason>`, followed by the same
checksum suffix. Example: `STOP,4*0D` (the checksum should always be produced by
the software rather than typed manually).

The E-stop latch is intentionally cleared only by resetting the MSP432. The
communication watchdog disables motors after 1000 ms without a valid command;
payload closing continues so a link failure does not leave the door open.

