#include "board_config.h"
#include "comms.h"
#include "motor.h"
#include "payload.h"
#include "servo.h"
#include <stdbool.h>
#include <stdint.h>
#include <ti/devices/msp432p4xx/driverlib/driverlib.h>

static volatile uint32_t milliseconds;

void SysTick_Handler(void) { ++milliseconds; }

static void clock_init(void)
{
    WDT_A_holdTimer();
    PCM_setCoreVoltageLevel(PCM_VCORE1);
    FlashCtl_setWaitState(FLASH_BANK0, 2U);
    FlashCtl_setWaitState(FLASH_BANK1, 2U);
    CS_setDCOCenteredFrequency(CS_DCO_FREQUENCY_48);
    CS_initClockSignal(CS_MCLK, CS_DCOCLK_SELECT, CS_CLOCK_DIVIDER_1);
    CS_initClockSignal(CS_HSMCLK, CS_DCOCLK_SELECT, CS_CLOCK_DIVIDER_4);
    CS_initClockSignal(CS_SMCLK, CS_DCOCLK_SELECT, CS_CLOCK_DIVIDER_4);
    SysTick_setPeriod(48000U - 1U);
    SysTick_enableInterrupt();
    SysTick_enableModule();
}

int main(void)
{
    robot_command_t command;
    uint32_t last_valid_command;
    uint16_t last_sequence = 0xFFFFU;
    bool estop_latched = false;
    clock_init();
    motor_init();             /* Safe startup: sleep pins low and PWM zero. */
    servo_init();
    payload_init();           /* Door commanded closed before interrupts. */
    comms_init();
    Interrupt_enableMaster();
    last_valid_command = milliseconds;

    for (;;) {
        payload_update(milliseconds);
        if ((uint32_t)(milliseconds - last_valid_command) > COMMUNICATION_WATCHDOG_MS) {
            motor_stop();
        }
        if (comms_poll(&command)) {
            last_valid_command = milliseconds;
            /* Re-ACK retransmissions without repeating actuator side effects. */
            if (command.sequence == last_sequence) {
                comms_ack(command.sequence, "DUPLICATE");
                continue;
            }
            last_sequence = command.sequence;
            switch (command.type) {
            case COMMAND_ESTOP:
                motor_stop();
                estop_latched = true;
                comms_ack(command.sequence, "ESTOP");
                break;
            case COMMAND_STOP:
                motor_stop();
                comms_ack(command.sequence, "STOPPED");
                break;
            case COMMAND_DRIVE:
                if (estop_latched || payload_busy()) comms_error(command.sequence, "INHIBITED");
                else { motor_set(command.left_percent, command.right_percent); comms_ack(command.sequence, "DRIVING"); }
                break;
            case COMMAND_DELIVER:
                motor_stop();
                if (estop_latched) comms_error(command.sequence, "ESTOP");
                else if (payload_start(milliseconds)) comms_ack(command.sequence, "DELIVERING");
                else comms_error(command.sequence, "BUSY");
                break;
            case COMMAND_PING:
                comms_ack(command.sequence, "READY");
                break;
            default:
                comms_error(command.sequence, "UNKNOWN");
                break;
            }
        }
        PCM_gotoLPM0();
    }
}

