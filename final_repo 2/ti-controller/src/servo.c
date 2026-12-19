#include "servo.h"
#include "board_config.h"
#include <ti/devices/msp432p4xx/driverlib/driverlib.h>

void servo_init(void)
{
    const Timer_A_UpModeConfig timer = {
        TIMER_A_CLOCKSOURCE_SMCLK, TIMER_A_CLOCKSOURCE_DIVIDER_4,
        SERVO_PERIOD_TICKS - 1U, TIMER_A_TAIE_INTERRUPT_DISABLE,
        TIMER_A_CCIE_CCR0_INTERRUPT_DISABLE, TIMER_A_DO_CLEAR
    };
    const Timer_A_CompareModeConfig servo_a = {
        TIMER_A_CAPTURECOMPARE_REGISTER_1, TIMER_A_CAPTURECOMPARE_INTERRUPT_DISABLE,
        TIMER_A_OUTPUTMODE_RESET_SET, SERVO_A_CLOSED_US * 3U
    };
    const Timer_A_CompareModeConfig servo_b = {
        TIMER_A_CAPTURECOMPARE_REGISTER_2, TIMER_A_CAPTURECOMPARE_INTERRUPT_DISABLE,
        TIMER_A_OUTPUTMODE_RESET_SET, SERVO_B_CLOSED_US * 3U
    };
    GPIO_setAsPeripheralModuleFunctionOutputPin(GPIO_PORT_P5, GPIO_PIN6 | GPIO_PIN7,
                                                GPIO_PRIMARY_MODULE_FUNCTION);
    Timer_A_configureUpMode(TIMER_A2_BASE, &timer);
    Timer_A_initCompare(TIMER_A2_BASE, &servo_a);
    Timer_A_initCompare(TIMER_A2_BASE, &servo_b);
    Timer_A_startCounter(TIMER_A2_BASE, TIMER_A_UP_MODE);
    servo_close_payload();
}

void servo_set_pulse_us(uint8_t channel, uint16_t pulse_us)
{
    if (pulse_us < SERVO_MIN_US) pulse_us = SERVO_MIN_US;
    if (pulse_us > SERVO_MAX_US) pulse_us = SERVO_MAX_US;
    Timer_A_setCompareValue(TIMER_A2_BASE,
        channel == 0U ? TIMER_A_CAPTURECOMPARE_REGISTER_1 : TIMER_A_CAPTURECOMPARE_REGISTER_2,
        pulse_us * 3U);
}

void servo_close_payload(void)
{
    servo_set_pulse_us(0U, SERVO_A_CLOSED_US);
    servo_set_pulse_us(1U, SERVO_B_CLOSED_US);
}

void servo_open_payload(void)
{
    servo_set_pulse_us(0U, SERVO_A_OPEN_US);
    servo_set_pulse_us(1U, SERVO_B_OPEN_US);
}

