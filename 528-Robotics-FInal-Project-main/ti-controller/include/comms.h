#ifndef COMMS_H_
#define COMMS_H_

#include <stdbool.h>
#include <stdint.h>

typedef enum {
    COMMAND_NONE,
    COMMAND_DRIVE,
    COMMAND_STOP,
    COMMAND_DELIVER,
    COMMAND_ESTOP,
    COMMAND_PING
} command_type_t;

typedef struct {
    command_type_t type;
    int8_t left_percent;
    int8_t right_percent;
    uint16_t sequence;
} robot_command_t;

void comms_init(void);
bool comms_poll(robot_command_t *command);
void comms_ack(uint16_t sequence, const char *state);
void comms_error(uint16_t sequence, const char *reason);

#endif

