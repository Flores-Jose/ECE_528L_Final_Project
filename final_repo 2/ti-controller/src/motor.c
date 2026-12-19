#include "motor.h"
#include "board_config.h"
#include <ti/devices/msp432p4xx/driverlib/driverlib.h>

static uint16_t duty_ticks(uint8_t percent)
{
    if (percent > 100U) percent = 100U;
    return (uint16_t)(((uint32_t)MOTOR_PWM_PERIOD_TICKS * percent) / 100U);
}

void motor_init(void)
{
    const Timer_A_UpModeConfig timer = {
        TIMER_A_CLOCKSOURCE_SMCLK, TIMER_A_CLOCKSOURCE_DIVIDER_1,
        MOTOR_PWM_PERIOD_TICKS - 1U, TIMER_A_TAIE_INTERRUPT_DISABLE,
        TIMER_A_CCIE_CCR0_INTERRUPT_DISABLE, TIMER_A_DO_CLEAR
    };
    const Timer_A_CompareModeConfig left = {
        TIMER_A_CAPTURECOMPARE_REGISTER_4, TIMER_A_CAPTURECOMPARE_INTERRUPT_DISABLE,
        TIMER_A_OUTPUTMODE_RESET_SET, 0U
    };
    const Timer_A_CompareModeConfig right = {
        TIMER_A_CAPTURECOMPARE_REGISTER_3, TIMER_A_CAPTURECOMPARE_INTERRUPT_DISABLE,
        TIMER_A_OUTPUTMODE_RESET_SET, 0U
    };
    GPIO_setAsOutputPin(MOTOR_LEFT_DIR_PORT, MOTOR_LEFT_DIR_PIN);
    GPIO_setAsOutputPin(MOTOR_RIGHT_DIR_PORT, MOTOR_RIGHT_DIR_PIN);
    GPIO_setAsOutputPin(MOTOR_LEFT_SLEEP_PORT, MOTOR_LEFT_SLEEP_PIN);
    GPIO_setAsOutputPin(MOTOR_RIGHT_SLEEP_PORT, MOTOR_RIGHT_SLEEP_PIN);
    GPIO_setOutputLowOnPin(MOTOR_LEFT_SLEEP_PORT, MOTOR_LEFT_SLEEP_PIN);
    GPIO_setOutputLowOnPin(MOTOR_RIGHT_SLEEP_PORT, MOTOR_RIGHT_SLEEP_PIN);
    GPIO_setAsPeripheralModuleFunctionOutputPin(GPIO_PORT_P2, GPIO_PIN6 | GPIO_PIN7,
                                                GPIO_PRIMARY_MODULE_FUNCTION);
    Timer_A_configureUpMode(TIMER_A0_BASE, &timer);
    Timer_A_initCompare(TIMER_A0_BASE, &left);
    Timer_A_initCompare(TIMER_A0_BASE, &right);
    Timer_A_startCounter(TIMER_A0_BASE, TIMER_A_UP_MODE);
    motor_stop();
}

void motor_set(int8_t left_percent, int8_t right_percent)
{
    uint8_t left = (uint8_t)(left_percent < 0 ? -left_percent : left_percent);
    uint8_t right = (uint8_t)(right_percent < 0 ? -right_percent : right_percent);
    if (left > 100U) left = 100U;
    if (right > 100U) right = 100U;
    GPIO_setOutputLowOnPin(MOTOR_LEFT_SLEEP_PORT, MOTOR_LEFT_SLEEP_PIN);
    GPIO_setOutputLowOnPin(MOTOR_RIGHT_SLEEP_PORT, MOTOR_RIGHT_SLEEP_PIN);
    Timer_A_setCompareValue(TIMER_A0_BASE, TIMER_A_CAPTURECOMPARE_REGISTER_4, 0U);
    Timer_A_setCompareValue(TIMER_A0_BASE, TIMER_A_CAPTURECOMPARE_REGISTER_3, 0U);
    if (left_percent < 0) GPIO_setOutputLowOnPin(MOTOR_LEFT_DIR_PORT, MOTOR_LEFT_DIR_PIN);
    else GPIO_setOutputHighOnPin(MOTOR_LEFT_DIR_PORT, MOTOR_LEFT_DIR_PIN);
    if (right_percent < 0) GPIO_setOutputLowOnPin(MOTOR_RIGHT_DIR_PORT, MOTOR_RIGHT_DIR_PIN);
    else GPIO_setOutputHighOnPin(MOTOR_RIGHT_DIR_PORT, MOTOR_RIGHT_DIR_PIN);
    GPIO_setOutputHighOnPin(MOTOR_LEFT_SLEEP_PORT, MOTOR_LEFT_SLEEP_PIN);
    GPIO_setOutputHighOnPin(MOTOR_RIGHT_SLEEP_PORT, MOTOR_RIGHT_SLEEP_PIN);
    Timer_A_setCompareValue(TIMER_A0_BASE, TIMER_A_CAPTURECOMPARE_REGISTER_4, duty_ticks(left));
    Timer_A_setCompareValue(TIMER_A0_BASE, TIMER_A_CAPTURECOMPARE_REGISTER_3, duty_ticks(right));
}

void motor_forward(uint8_t percent) { motor_set((int8_t)percent, (int8_t)percent); }
void motor_reverse(uint8_t percent) { motor_set(-(int8_t)percent, -(int8_t)percent); }
void motor_left(uint8_t percent) { motor_set(-(int8_t)percent, (int8_t)percent); }
void motor_right(uint8_t percent) { motor_set((int8_t)percent, -(int8_t)percent); }

void motor_stop(void)
{
    Timer_A_setCompareValue(TIMER_A0_BASE, TIMER_A_CAPTURECOMPARE_REGISTER_4, 0U);
    Timer_A_setCompareValue(TIMER_A0_BASE, TIMER_A_CAPTURECOMPARE_REGISTER_3, 0U);
    GPIO_setOutputLowOnPin(MOTOR_LEFT_SLEEP_PORT, MOTOR_LEFT_SLEEP_PIN);
    GPIO_setOutputLowOnPin(MOTOR_RIGHT_SLEEP_PORT, MOTOR_RIGHT_SLEEP_PIN);
}

