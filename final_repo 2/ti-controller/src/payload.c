#include "payload.h"
#include "board_config.h"
#include "servo.h"

static payload_state_t state;
static uint32_t deadline_ms;

void payload_init(void) { state = PAYLOAD_CLOSED; deadline_ms = 0U; servo_close_payload(); }
bool payload_busy(void) { return state != PAYLOAD_CLOSED && state != PAYLOAD_FAULT; }
payload_state_t payload_state(void) { return state; }

bool payload_start(uint32_t now_ms)
{
    if (state != PAYLOAD_CLOSED) return false;
    servo_open_payload();
    state = PAYLOAD_OPENING;
    deadline_ms = now_ms + PAYLOAD_OPEN_MOVE_MS;
    return true;
}

void payload_update(uint32_t now_ms)
{
    if ((int32_t)(now_ms - deadline_ms) < 0) return;
    switch (state) {
    case PAYLOAD_OPENING:
        state = PAYLOAD_HOLDING;
        deadline_ms = now_ms + PAYLOAD_HOLD_MS;
        break;
    case PAYLOAD_HOLDING:
        servo_close_payload();
        state = PAYLOAD_CLOSING;
        deadline_ms = now_ms + PAYLOAD_CLOSE_MOVE_MS;
        break;
    case PAYLOAD_CLOSING:
        state = PAYLOAD_CLOSED;
        break;
    default:
        break;
    }
}
