#ifndef SERVO_H_
#define SERVO_H_

#include <stdint.h>

void servo_init(void);
void servo_set_pulse_us(uint8_t channel, uint16_t pulse_us);
void servo_close_payload(void);
void servo_open_payload(void);

#endif

