/**
 * @file test_cmd.c
 * @brief The host's commands and the record lines (#84).
 *
 * Traces to: S2LP-DD-KITFW.
 */

#include <string.h>

#include "unity.h"

#include "cmd.h"
#include "fake_hal.h"
#include "ring.h"
#include "rx.h"
#include "s2lp.h"

void setUp(void)
{
	fake_hal_reset();
	ring_reset();
}

void tearDown(void)
{
	rx_stop();
}

static void test_cmd_run(const char *command)
{
	char line[PROTO_LINE_MAX + 1U];

	(void)strncpy(line, command, PROTO_LINE_MAX);
	line[PROTO_LINE_MAX] = '\0';
	fake_hal_clear_output();
	cmd_handle_line(line);
}

static void test_id_names_firmware_protocol_and_silicon(void)
{
	test_cmd_run("id");
	TEST_ASSERT_EQUAL_STRING("ok etb-s2lp-kit V1.01.0000 proto=2 silicon=c1\r\n",
		fake_hal_output());
}

static void test_wr_then_rd(void)
{
	test_cmd_run("wr 50 0000aa43");
	TEST_ASSERT_EQUAL_STRING("ok\r\n", fake_hal_output());
	TEST_ASSERT_EQUAL_HEX8(0xAAU, fake_hal_register(0x52U));
	test_cmd_run("rd 50 4");
	TEST_ASSERT_EQUAL_STRING("ok 0000aa43\r\n", fake_hal_output());
	test_cmd_run("rd 0x50 4");
	TEST_ASSERT_EQUAL_STRING("err bad argument\r\n", fake_hal_output());
}

static void test_bad_arguments_are_refused(void)
{
	static const char *const bad[] = {
		"rd 50", "rd 50 0", "rd 50 129", "rd 1ff 1", "rd zz 1",
		"wr 50", "wr 50 abc", "wr 50 0g", "cmd", "cmd 100",
		"sdn 2", "rx", "rx go", "rx start 1,2,3,4,5,6,7,8,9", "rx start a2,,9f",
		"rd 50 4 extra extra", "tx", "tx 0", "tx 0g", "tx 01 02",
	};
	uint32_t index;

	for (index = 0U; index < (sizeof(bad) / sizeof(bad[0])); index++)
	{
		test_cmd_run(bad[index]);
		TEST_ASSERT_EQUAL_STRING_MESSAGE("err bad argument\r\n", fake_hal_output(), bad[index]);
	}
	test_cmd_run("help");
	TEST_ASSERT_EQUAL_STRING("err unknown command\r\n", fake_hal_output());
	test_cmd_run("   ");
	TEST_ASSERT_EQUAL_STRING("", fake_hal_output());
}

static void test_cmd_strobes_and_reports_status(void)
{
	test_cmd_run("cmd 62");
	TEST_ASSERT_EQUAL_STRING("ok 5207\r\n", fake_hal_output());
	TEST_ASSERT_EQUAL_HEX8(0x62U, fake_hal_command(0U));
}

static void test_sdn(void)
{
	test_cmd_run("sdn 1");
	TEST_ASSERT_TRUE(fake_hal_shutdown());
	test_cmd_run("sdn 0");
	TEST_ASSERT_FALSE(fake_hal_shutdown());
	TEST_ASSERT_EQUAL_STRING("ok\r\n", fake_hal_output());
}

static void test_tx_sends_and_answers_ok(void)
{
	test_cmd_run("sdn 0");
	fake_hal_set_register(0x32U, 0x14U);
	test_cmd_run("tx 455442");
	TEST_ASSERT_EQUAL_STRING("ok\r\n", fake_hal_output());
	TEST_ASSERT_EQUAL_UINT32(3U, fake_hal_sent_length());
	TEST_ASSERT_EQUAL_HEX8(0x42U, fake_hal_sent()[2]);
	TEST_ASSERT_EQUAL_HEX8(0x14U, fake_hal_register(0x32U));     /* restored */
}

static void test_tx_in_shutdown_is_answered_at_once(void)
{
	test_cmd_run("sdn 1");
	test_cmd_run("tx 01");
	TEST_ASSERT_EQUAL_STRING("err shutdown\r\n", fake_hal_output());
	TEST_ASSERT_EQUAL_UINT32(0U, fake_hal_command_count());
	TEST_ASSERT_EQUAL_UINT32(0U, fake_hal_tx_count());
}

static void test_tx_with_the_radio_not_ready_is_refused(void)
{
	test_cmd_run("sdn 0");
	fake_hal_set_register(S2LP_MC_STATE0, 0x67U);    /* RX (0x33), XO on */
	test_cmd_run("tx 01");
	TEST_ASSERT_EQUAL_STRING("err not ready\r\n", fake_hal_output());
	TEST_ASSERT_EQUAL_UINT32(0U, fake_hal_tx_count());
}

static void test_tx_takes_128_bytes_and_no_more(void)
{
	char line[PROTO_LINE_MAX + 1U];
	uint32_t index;

	test_cmd_run("sdn 0");
	(void)strcpy(line, "tx ");
	for (index = 0U; index < (2U * PROTO_MAX_PAYLOAD); index++)
	{
		line[3U + index] = 'a';
	}
	line[3U + (2U * PROTO_MAX_PAYLOAD)] = '\0';
	test_cmd_run(line);
	TEST_ASSERT_EQUAL_STRING("ok\r\n", fake_hal_output());
	TEST_ASSERT_EQUAL_UINT32(PROTO_MAX_PAYLOAD, fake_hal_sent_length());

	line[3U + (2U * PROTO_MAX_PAYLOAD)] = 'a';
	line[4U + (2U * PROTO_MAX_PAYLOAD)] = 'a';
	line[5U + (2U * PROTO_MAX_PAYLOAD)] = '\0';
	test_cmd_run(line);
	TEST_ASSERT_EQUAL_STRING("err bad argument\r\n", fake_hal_output());
	TEST_ASSERT_EQUAL_UINT32(1U, fake_hal_tx_count());
}

static void test_tx_timeout_and_fifo_error_are_answered(void)
{
	test_cmd_run("sdn 0");
	fake_hal_set_tx_outcome(0U);
	test_cmd_run("tx 01");
	TEST_ASSERT_EQUAL_STRING("err tx timeout\r\n", fake_hal_output());
	fake_hal_set_tx_outcome(S2LP_IRQ_TX_FIFO_ERROR);
	test_cmd_run("tx 01");
	TEST_ASSERT_EQUAL_STRING("err tx fifo error\r\n", fake_hal_output());
}

static void test_tx_refused_while_receiving_then_receiving_works(void)
{
	const uint8_t payload[] = {0x5CU};

	test_cmd_run("sdn 0");
	test_cmd_run("tx 01");
	TEST_ASSERT_EQUAL_STRING("ok\r\n", fake_hal_output());
	test_cmd_run("rx start");
	test_cmd_run("tx 01");
	TEST_ASSERT_EQUAL_STRING("err receiving\r\n", fake_hal_output());
	TEST_ASSERT_EQUAL_UINT32(1U, fake_hal_tx_count());
	fake_hal_queue_frame(payload, 1U);
	fake_hal_raise_irq(S2LP_IRQ_RX_DATA_READY);
	rx_on_irq();
	test_cmd_run("rx stop");
	TEST_ASSERT_EQUAL_STRING_LEN("f 0 ", fake_hal_output(), 4U);
	TEST_ASSERT_NOT_NULL(strstr(fake_hal_output(), "ok frames=1 rejects=0"));
}

static void test_receiving_refuses_register_access_but_answers_stat(void)
{
	test_cmd_run("rx start a2,9f");
	TEST_ASSERT_EQUAL_STRING("ok\r\n", fake_hal_output());
	test_cmd_run("rd 50 1");
	TEST_ASSERT_EQUAL_STRING("err receiving\r\n", fake_hal_output());
	test_cmd_run("stat");
	TEST_ASSERT_EQUAL_STRING(
		"ok running=1 frames=0 rejects=0 overflows=0 deaf_max_us=0 queued=0 uart_overruns=0\r\n",
		fake_hal_output());
	test_cmd_run("rx stop");
	TEST_ASSERT_EQUAL_STRING("ok frames=0 rejects=0 overflows=0 deaf_max_us=0\r\n",
		fake_hal_output());
	test_cmd_run("rd 50 1");
	TEST_ASSERT_EQUAL_STRING("ok 00\r\n", fake_hal_output());
}

static void test_rx_stop_sends_what_is_queued_before_its_answer(void)
{
	const uint8_t payload[] = {0x5CU, 0x17U};

	test_cmd_run("rx start");
	fake_hal_set_time(5U);
	fake_hal_queue_frame(payload, 2U);
	fake_hal_raise_irq(S2LP_IRQ_RX_DATA_READY);
	rx_on_irq();
	fake_hal_raise_irq(S2LP_IRQ_RX_DATA_DISC);
	rx_on_irq();
	test_cmd_run("rx stop");
	/* The fake board takes 1 us per SPI byte: the frame's interrupt, at 5 us,
	   takes 17 bytes, so the rejection's is at 22 us. */
	TEST_ASSERT_EQUAL_STRING("f 0 5 2 - 5c17\r\nr 1 22 00000002\r\n"
		"ok frames=1 rejects=1 overflows=0 deaf_max_us=17\r\n", fake_hal_output());
	TEST_ASSERT_EQUAL_UINT32(0U, ring_count());
}

static void test_a_line_too_long_is_refused(void)
{
	fake_hal_clear_output();
	cmd_line_too_long();
	TEST_ASSERT_EQUAL_STRING("err line too long\r\n", fake_hal_output());
}

static void test_record_lines(void)
{
	char out[CMD_OUT_MAX];
	ring_record_t record;
	uint32_t length;

	(void)memset(&record, 0, sizeof(record));
	record.kind = PROTO_KIND_FRAME;
	record.seq = 7U;
	record.time_us = 4000000123U;
	record.length = 3U;
	record.payload[0] = 0x5CU;
	record.payload[1] = 0x17U;
	record.payload[2] = 0x12U;
	record.register_count = 2U;
	record.registers[0] = 0x41U;
	record.registers[1] = 0x30U;
	length = cmd_format_record(&record, out);
	out[length] = '\0';
	TEST_ASSERT_EQUAL_STRING("f 7 4000000123 3 4130 5c1712\r\n", out);

	record.register_count = 0U;
	length = cmd_format_record(&record, out);
	out[length] = '\0';
	TEST_ASSERT_EQUAL_STRING("f 7 4000000123 3 - 5c1712\r\n", out);

	record.kind = PROTO_KIND_REJECT;
	record.irq = 0x12U;
	length = cmd_format_record(&record, out);
	out[length] = '\0';
	TEST_ASSERT_EQUAL_STRING("r 7 4000000123 00000012\r\n", out);
}

static void test_a_full_frame_fits_the_line(void)
{
	char out[CMD_OUT_MAX];
	ring_record_t record;
	uint32_t length;

	(void)memset(&record, 0xFF, sizeof(record));
	record.kind = PROTO_KIND_FRAME;
	record.length = PROTO_MAX_PAYLOAD;
	record.register_count = PROTO_MAX_REGISTERS;
	length = cmd_format_record(&record, out);
	TEST_ASSERT_EQUAL_INT('\n', out[length - 1U]);
	/* "f " 2, seq 10, " " 1, time 10, " " 1, length 3, " " 1, registers 16, " " 1, payload 256, CRLF 2 */
	TEST_ASSERT_EQUAL_UINT32(303U, length);
}

int main(void)
{
	UNITY_BEGIN();
	RUN_TEST(test_id_names_firmware_protocol_and_silicon);
	RUN_TEST(test_wr_then_rd);
	RUN_TEST(test_bad_arguments_are_refused);
	RUN_TEST(test_cmd_strobes_and_reports_status);
	RUN_TEST(test_sdn);
	RUN_TEST(test_tx_sends_and_answers_ok);
	RUN_TEST(test_tx_in_shutdown_is_answered_at_once);
	RUN_TEST(test_tx_with_the_radio_not_ready_is_refused);
	RUN_TEST(test_tx_takes_128_bytes_and_no_more);
	RUN_TEST(test_tx_timeout_and_fifo_error_are_answered);
	RUN_TEST(test_tx_refused_while_receiving_then_receiving_works);
	RUN_TEST(test_receiving_refuses_register_access_but_answers_stat);
	RUN_TEST(test_rx_stop_sends_what_is_queued_before_its_answer);
	RUN_TEST(test_a_line_too_long_is_refused);
	RUN_TEST(test_record_lines);
	RUN_TEST(test_a_full_frame_fits_the_line);
	return UNITY_END();
}
