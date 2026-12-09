/**
 * @file tx.h
 * @brief Sending one packet from the radio's TX FIFO (#463).
 *
 * The send is polled: the radio's IRQ_STATUS is read until it reports the
 * packet sent. The nIRQ line, its routing on GPIO3 and the interrupt mask are
 * left as they are, so the receive path is not touched.
 *
 * Traces to: S2LP-DD-KITFW.
 */

#ifndef TX_H
#define TX_H

#include <stdint.h>

/** Longest wait for the radio to report the packet sent, in microseconds. */
#define TX_TIMEOUT_US           (3000000UL)

/** Time between two reads of IRQ_STATUS while waiting, in microseconds. */
#define TX_POLL_US              (100UL)

/**
 * @brief How a send ended.
 */
typedef enum
{
	TX_RESULT_SENT,                     /**< The radio reported the packet sent. */
	TX_RESULT_TIMEOUT,                  /**< Not reported within TX_TIMEOUT_US. */
	TX_RESULT_FIFO_ERROR,               /**< The radio reported a TX FIFO error. */
	TX_RESULT_BAD_LENGTH                /**< 0 bytes, or more than the FIFO holds. */
} tx_result_t;

/**
 * @brief Send one packet of 1 .. PROTO_MAX_PAYLOAD bytes, and wait until it is sent.
 *
 * Flushes the TX FIFO, sets the packet handler's length (PCKTLEN1/0) to the
 * payload's, writes the payload to the FIFO, clears IRQ_STATUS and strobes
 * TX. After a send the radio is back in READY by itself, and its TX FIFO is
 * flushed; on a timeout or a FIFO error the radio is aborted to READY and
 * its TX FIFO flushed. Everything else (frequency, modulation, TX source,
 * power) is the host's register setup.
 * Not to be called while receiving.
 *
 * @param payload The bytes to send.
 * @param length  How many.
 * @return How the send ended.
 */
tx_result_t tx_send(const uint8_t *payload, uint32_t length);

#endif /* TX_H */
