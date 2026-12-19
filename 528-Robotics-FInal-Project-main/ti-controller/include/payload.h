#ifndef PAYLOAD_H_
#define PAYLOAD_H_

#include <stdbool.h>
#include <stdint.h>

typedef enum {
    PAYLOAD_CLOSED,
    PAYLOAD_OPENING,
    PAYLOAD_HOLDING,
    PAYLOAD_CLOSING,
    PAYLOAD_FAULT
} payload_state_t;

void payload_init(void);
bool payload_start(uint32_t now_ms);
void payload_update(uint32_t now_ms);
payload_state_t payload_state(void);
bool payload_busy(void);

#endif

