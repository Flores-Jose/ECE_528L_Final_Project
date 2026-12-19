#ifndef MOTOR_H_
#define MOTOR_H_

#include <stdint.h>

void motor_init(void);
void motor_set(int8_t left_percent, int8_t right_percent);
void motor_forward(uint8_t percent);
void motor_reverse(uint8_t percent);
void motor_left(uint8_t percent);
void motor_right(uint8_t percent);
void motor_stop(void);

#endif

