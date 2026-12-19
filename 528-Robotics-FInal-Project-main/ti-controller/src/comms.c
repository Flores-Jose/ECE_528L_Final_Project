#include "comms.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <ti/devices/msp432p4xx/driverlib/driverlib.h>

#define RX_SIZE 128U
#define LINE_SIZE 80U

static volatile char rx_buffer[RX_SIZE];
static volatile uint16_t rx_head;
static volatile uint16_t rx_tail;

static uint8_t checksum(const char *text)
{
    uint8_t value = 0U;
    while (*text != '\0') value ^= (uint8_t)*text++;
    return value;
}

static void send_payload(const char *payload)
{
    char frame[96];
    size_t i;
    (void)snprintf(frame, sizeof(frame), "%s*%02X\n", payload, checksum(payload));
    for (i = 0U; frame[i] != '\0'; ++i) {
        while (!(EUSCI_A2->IFG & EUSCI_A_IFG_TXIFG));
        EUSCI_A2->TXBUF = (uint8_t)frame[i];
    }
}

void comms_init(void)
{
    const eUSCI_UART_ConfigV1 config = {
        EUSCI_A_UART_CLOCKSOURCE_SMCLK, 6U, 8U, 0x20U,
        EUSCI_A_UART_NO_PARITY, EUSCI_A_UART_LSB_FIRST,
        EUSCI_A_UART_ONE_STOP_BIT, EUSCI_A_UART_MODE,
        EUSCI_A_UART_OVERSAMPLING_BAUDRATE_GENERATION,
        EUSCI_A_UART_8_BIT_LEN
    };
    rx_head = rx_tail = 0U;
    GPIO_setAsPeripheralModuleFunctionInputPin(GPIO_PORT_P3, GPIO_PIN2,
                                               GPIO_PRIMARY_MODULE_FUNCTION);
    GPIO_setAsPeripheralModuleFunctionOutputPin(GPIO_PORT_P3, GPIO_PIN3,
                                                GPIO_PRIMARY_MODULE_FUNCTION);
    UART_initModule(EUSCI_A2_BASE, &config);
    UART_enableModule(EUSCI_A2_BASE);
    UART_enableInterrupt(EUSCI_A2_BASE, EUSCI_A_UART_RECEIVE_INTERRUPT);
    Interrupt_enableInterrupt(INT_EUSCIA2);
}

void EUSCIA2_IRQHandler(void)
{
    if (UART_getEnabledInterruptStatus(EUSCI_A2_BASE) & EUSCI_A_UART_RECEIVE_INTERRUPT_FLAG) {
        uint16_t next;
        UART_clearInterruptFlag(EUSCI_A2_BASE, EUSCI_A_UART_RECEIVE_INTERRUPT_FLAG);
        next = (uint16_t)((rx_head + 1U) % RX_SIZE);
        if (next != rx_tail) {
            rx_buffer[rx_head] = (char)UART_receiveData(EUSCI_A2_BASE);
            rx_head = next;
        }
    }
}

static bool read_line(char *line, size_t capacity)
{
    static size_t length;
    while (rx_tail != rx_head) {
        char c = rx_buffer[rx_tail];
        rx_tail = (uint16_t)((rx_tail + 1U) % RX_SIZE);
        if (c == '\n') {
            line[length] = '\0';
            length = 0U;
            return true;
        }
        if (c != '\r' && length + 1U < capacity) line[length++] = c;
        else if (length + 1U >= capacity) length = 0U;
    }
    return false;
}

bool comms_poll(robot_command_t *command)
{
    static char line[LINE_SIZE];
    char *star, *token;
    unsigned int supplied;
    long values[3] = {0};
    int count = 0;
    if (!read_line(line, sizeof(line))) return false;
    star = strrchr(line, '*');
    if (star == NULL || sscanf(star + 1, "%2x", &supplied) != 1) return false;
    *star = '\0';
    if (checksum(line) != (uint8_t)supplied) return false;
    token = strtok(line, ",");
    if (token == NULL) return false;
    if (strcmp(token, "DRIVE") == 0) command->type = COMMAND_DRIVE;
    else if (strcmp(token, "STOP") == 0) command->type = COMMAND_STOP;
    else if (strcmp(token, "DELIVER") == 0) command->type = COMMAND_DELIVER;
    else if (strcmp(token, "ESTOP") == 0) command->type = COMMAND_ESTOP;
    else if (strcmp(token, "PING") == 0) command->type = COMMAND_PING;
    else return false;
    while (count < 3 && (token = strtok(NULL, ",")) != NULL) values[count++] = strtol(token, NULL, 10);
    if (command->type == COMMAND_DRIVE) {
        if (count != 3 || values[0] < -100 || values[0] > 100 || values[1] < -100 || values[1] > 100 || values[2] < 0 || values[2] > 65535) return false;
        command->left_percent = (int8_t)values[0];
        command->right_percent = (int8_t)values[1];
        command->sequence = (uint16_t)values[2];
    } else {
        if (count != 1 || values[0] < 0 || values[0] > 65535) return false;
        command->sequence = (uint16_t)values[0];
    }
    return true;
}

void comms_ack(uint16_t sequence, const char *state)
{
    char payload[64];
    (void)snprintf(payload, sizeof(payload), "ACK,%u,%s", sequence, state);
    send_payload(payload);
}

void comms_error(uint16_t sequence, const char *reason)
{
    char payload[64];
    (void)snprintf(payload, sizeof(payload), "ERR,%u,%s", sequence, reason);
    send_payload(payload);
}

