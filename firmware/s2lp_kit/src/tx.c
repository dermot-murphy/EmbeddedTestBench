/**
 * @file tx.c
 * @brief Sending one packet from the radio's TX FIFO (#463).
 *
 * Traces to: S2LP-DD-KITFW.
 */

#include "tx.h"

#include <stdbool.h>

#include "hal.h"
#include "protocol.h"
#include "s2lp.h"

/** Bits in a byte, for the packet length's two registers. */
#define TX_BYTE_BITS            (8U)

/**
 * @brief Take the radio out of TX and empty its TX FIFO.
 */
static void tx_abort(void)
{
	s2lp_command(S2LP_CMD_SABORT);
	s2lp_command(S2LP_CMD_FLUSHTXFIFO);
	(void)s2lp_irq_status();
}

/**
 * @brief Wait for the radio to report the packet sent, or a FIFO error.
 */
static tx_result_t tx_wait(void)
{
	tx_result_t result = TX_RESULT_TIMEOUT;
	uint32_t started = hal_time_us();
	bool waiting = true;

	while (waiting)
	{
		uint32_t irq = s2lp_irq_status();

		if ((irq & S2LP_IRQ_TX_DATA_SENT) != 0U)
		{
			result = TX_RESULT_SENT;
			waiting = false;
		}
		else if ((irq & S2LP_IRQ_TX_FIFO_ERROR) != 0U)
		{
			result = TX_RESULT_FIFO_ERROR;
			waiting = false;
		}
		else if ((hal_time_us() - started) >= TX_TIMEOUT_US)
		{
			waiting = false;
		}
		else
		{
			hal_delay_us(TX_POLL_US);
		}
	}
	return result;
}

tx_result_t tx_send(const uint8_t *payload, uint32_t length)
{
	tx_result_t result = TX_RESULT_BAD_LENGTH;

	if ((length > 0U) && (length <= PROTO_MAX_PAYLOAD))
	{
		uint8_t packet_length[2];

		packet_length[0] = (uint8_t)(length >> TX_BYTE_BITS);
		packet_length[1] = (uint8_t)(length & 0xFFU);
		s2lp_command(S2LP_CMD_FLUSHTXFIFO);
		s2lp_write(S2LP_PCKTLEN1, packet_length, 2U);
		s2lp_write(S2LP_FIFO, payload, length);
		(void)s2lp_irq_status();
		s2lp_command(S2LP_CMD_TX);
		result = tx_wait();
		if (result == TX_RESULT_SENT)
		{
			/* On the kit the radio's TX FIFO count read 1, not 0, after
			   sends of 20 and 128 bytes (#463, on hardware): flushed, so
			   the FIFO is left empty whatever the count says. */
			s2lp_command(S2LP_CMD_FLUSHTXFIFO);
		}
		else
		{
			tx_abort();
		}
	}
	return result;
}
