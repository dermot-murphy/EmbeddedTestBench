/**
 * @file test_tx.c
 * @brief Sending one packet from the TX FIFO (#463).
 *
 * Traces to: S2LP-DD-KITFW.
 */

#include <string.h>

#include "unity.h"

#include "fake_hal.h"
#include "protocol.h"
#include "s2lp.h"
#include "tx.h"

void setUp(void)
{
	fake_hal_reset();
}

void tearDown(void)
{
}

/** Whether the strobe was sent, anywhere in the log. */
static bool test_strobed(uint8_t code)
{
	bool found = false;
	uint32_t index;

	for (index = 0U; index < fake_hal_command_count(); index++)
	{
		if (fake_hal_command(index) == code)
		{
			found = true;
		}
	}
	return found;
}

static void test_a_packet_is_sent_with_its_length(void)
{
	const uint8_t payload[] = {0x45U, 0x54U, 0x42U};

	TEST_ASSERT_EQUAL_INT(TX_RESULT_SENT, tx_send(payload, 3U));
	TEST_ASSERT_EQUAL_UINT32(1U, fake_hal_tx_count());
	TEST_ASSERT_EQUAL_UINT32(3U, fake_hal_sent_length());
	TEST_ASSERT_EQUAL_HEX8_ARRAY(payload, fake_hal_sent(), 3U);
	/* Flush, TX, flush: no abort, so the radio is left in READY, FIFO empty. */
	TEST_ASSERT_EQUAL_UINT32(3U, fake_hal_command_count());
	TEST_ASSERT_EQUAL_HEX8(S2LP_CMD_FLUSHTXFIFO, fake_hal_command(0U));
	TEST_ASSERT_EQUAL_HEX8(S2LP_CMD_TX, fake_hal_command(1U));
	TEST_ASSERT_EQUAL_HEX8(S2LP_CMD_FLUSHTXFIFO, fake_hal_command(2U));
	TEST_ASSERT_FALSE(test_strobed(S2LP_CMD_SABORT));
}

static void test_a_full_fifo_is_sent(void)
{
	uint8_t payload[PROTO_MAX_PAYLOAD];
	uint32_t index;

	for (index = 0U; index < PROTO_MAX_PAYLOAD; index++)
	{
		payload[index] = (uint8_t)index;
	}
	TEST_ASSERT_EQUAL_INT(TX_RESULT_SENT, tx_send(payload, PROTO_MAX_PAYLOAD));
	TEST_ASSERT_EQUAL_UINT32(PROTO_MAX_PAYLOAD, fake_hal_sent_length());
	TEST_ASSERT_EQUAL_HEX8_ARRAY(payload, fake_hal_sent(), PROTO_MAX_PAYLOAD);
}

static void test_what_an_earlier_send_left_in_the_fifo_is_flushed(void)
{
	const uint8_t stale[] = {0xAAU, 0xBBU};
	const uint8_t payload[] = {0x01U};

	s2lp_write(S2LP_FIFO, stale, 2U);
	TEST_ASSERT_EQUAL_UINT32(2U, fake_hal_tx_fifo_length());
	TEST_ASSERT_EQUAL_INT(TX_RESULT_SENT, tx_send(payload, 1U));
	TEST_ASSERT_EQUAL_UINT32(1U, fake_hal_sent_length());
	TEST_ASSERT_EQUAL_HEX8(0x01U, fake_hal_sent()[0]);
}

static void test_a_stale_tx_sent_does_not_end_the_wait(void)
{
	const uint8_t payload[] = {0x01U};

	/* Left over from before: cleared before the strobe, so this send times out. */
	fake_hal_raise_irq(S2LP_IRQ_TX_DATA_SENT);
	fake_hal_set_tx_outcome(0U);
	TEST_ASSERT_EQUAL_INT(TX_RESULT_TIMEOUT, tx_send(payload, 1U));
}

static void test_a_timeout_aborts_and_flushes(void)
{
	const uint8_t payload[] = {0x01U, 0x02U};

	fake_hal_set_time(0xFFFFF000U);           /* the timer wraps during the wait */
	fake_hal_set_tx_outcome(0U);
	TEST_ASSERT_EQUAL_INT(TX_RESULT_TIMEOUT, tx_send(payload, 2U));
	TEST_ASSERT_TRUE((hal_time_us() - 0xFFFFF000U) >= TX_TIMEOUT_US);
	TEST_ASSERT_TRUE((hal_time_us() - 0xFFFFF000U) < (TX_TIMEOUT_US + 1000U));
	TEST_ASSERT_TRUE(test_strobed(S2LP_CMD_SABORT));
	TEST_ASSERT_EQUAL_HEX8(S2LP_CMD_FLUSHTXFIFO,
		fake_hal_command(fake_hal_command_count() - 1U));
	TEST_ASSERT_EQUAL_UINT32(0U, fake_hal_tx_fifo_length());
}

static void test_a_fifo_error_aborts_and_flushes(void)
{
	const uint8_t payload[] = {0x01U};

	fake_hal_set_tx_outcome(S2LP_IRQ_TX_FIFO_ERROR);
	TEST_ASSERT_EQUAL_INT(TX_RESULT_FIFO_ERROR, tx_send(payload, 1U));
	TEST_ASSERT_TRUE(test_strobed(S2LP_CMD_SABORT));
	TEST_ASSERT_EQUAL_UINT32(0U, fake_hal_tx_fifo_length());
}

static void test_no_bytes_or_too_many_are_not_sent(void)
{
	uint8_t payload[PROTO_MAX_PAYLOAD + 1U];

	(void)memset(payload, 0, sizeof(payload));
	TEST_ASSERT_EQUAL_INT(TX_RESULT_BAD_LENGTH, tx_send(payload, 0U));
	TEST_ASSERT_EQUAL_INT(TX_RESULT_BAD_LENGTH, tx_send(payload, PROTO_MAX_PAYLOAD + 1U));
	TEST_ASSERT_EQUAL_UINT32(0U, fake_hal_command_count());
}

/** Set PCKTLEN1/0 as the host's setup would, send with this outcome, check it is back. */
static void test_tx_length_restored(uint32_t outcome, tx_result_t expected)
{
	const uint8_t payload[] = {0x01U, 0x02U, 0x03U};

	fake_hal_reset();
	fake_hal_set_register(S2LP_PCKTLEN1, 0x00U);
	fake_hal_set_register(S2LP_PCKTLEN1 + 1U, 0x14U);
	fake_hal_set_tx_outcome(outcome);
	TEST_ASSERT_EQUAL_INT(expected, tx_send(payload, 3U));
	TEST_ASSERT_EQUAL_UINT32(1U, fake_hal_tx_count());
	TEST_ASSERT_EQUAL_HEX8(0x00U, fake_hal_register(S2LP_PCKTLEN1));
	TEST_ASSERT_EQUAL_HEX8(0x14U, fake_hal_register(S2LP_PCKTLEN1 + 1U));
}

static void test_the_packet_length_is_restored_on_every_path(void)
{
	test_tx_length_restored(S2LP_IRQ_TX_DATA_SENT, TX_RESULT_SENT);
	TEST_ASSERT_EQUAL_UINT32(3U, fake_hal_sent_length());   /* sent with 3, not 20 */
	test_tx_length_restored(0U, TX_RESULT_TIMEOUT);
	test_tx_length_restored(S2LP_IRQ_TX_FIFO_ERROR, TX_RESULT_FIFO_ERROR);
}

static void test_nothing_is_touched_unless_the_radio_is_ready(void)
{
	const uint8_t payload[] = {0x01U};

	fake_hal_set_register(S2LP_MC_STATE0, 0x67U);    /* RX (0x33), XO on */
	TEST_ASSERT_EQUAL_INT(TX_RESULT_NOT_READY, tx_send(payload, 1U));
	fake_hal_set_register(S2LP_MC_STATE0, 0x01U);    /* READY, XO on */
	fake_hal_set_tx_outcome(0U);
	TEST_ASSERT_EQUAL_UINT32(0U, fake_hal_command_count());
	TEST_ASSERT_EQUAL_UINT32(0U, fake_hal_tx_fifo_length());
	TEST_ASSERT_EQUAL_INT(TX_RESULT_TIMEOUT, tx_send(payload, 1U));
}

static void test_the_interrupt_routing_is_not_touched(void)
{
	const uint8_t payload[] = {0x01U};

	fake_hal_set_register(S2LP_GPIO3_CONF, 0xA2U);
	fake_hal_set_register(S2LP_IRQ_MASK3 + 3U, 0x43U);
	TEST_ASSERT_EQUAL_INT(TX_RESULT_SENT, tx_send(payload, 1U));
	TEST_ASSERT_EQUAL_HEX8(0xA2U, fake_hal_register(S2LP_GPIO3_CONF));
	TEST_ASSERT_EQUAL_HEX8(0x43U, fake_hal_register(S2LP_IRQ_MASK3 + 3U));
	TEST_ASSERT_FALSE(fake_hal_irq_enabled());
}

int main(void)
{
	UNITY_BEGIN();
	RUN_TEST(test_a_packet_is_sent_with_its_length);
	RUN_TEST(test_a_full_fifo_is_sent);
	RUN_TEST(test_what_an_earlier_send_left_in_the_fifo_is_flushed);
	RUN_TEST(test_a_stale_tx_sent_does_not_end_the_wait);
	RUN_TEST(test_a_timeout_aborts_and_flushes);
	RUN_TEST(test_a_fifo_error_aborts_and_flushes);
	RUN_TEST(test_no_bytes_or_too_many_are_not_sent);
	RUN_TEST(test_the_packet_length_is_restored_on_every_path);
	RUN_TEST(test_nothing_is_touched_unless_the_radio_is_ready);
	RUN_TEST(test_the_interrupt_routing_is_not_touched);
	return UNITY_END();
}
