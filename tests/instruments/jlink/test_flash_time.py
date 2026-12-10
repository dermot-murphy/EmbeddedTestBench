"""The gdb backend's flash time includes the GDB Server's programming (#472).

Traces to: SWE4-UT-JLINK, JLINK-FR-020.
"""

from __future__ import annotations


class TestFlashTime:  # pylint: disable=too-few-public-methods
    """Timed up to a read of the first bytes loaded."""

    def test_the_flash_time_includes_the_programming(self, probe, caplog):
        """The GDB Server programs the flash at the next target access after
        'load': 0.20 s logged for 823 200 bytes on 5C168B, the next command
        28.1 s later (#472). A read of the first byte loaded ends the timing."""
        simulator = probe.session.transport.responder
        with caplog.at_level("INFO"):
            result = probe.flash(verify=False)
        log = simulator.command_log
        load = max(i for i, c in enumerate(log) if '"load' in c)
        first = min(address for address, _size in result.sections.values())
        assert "-data-read-memory-bytes 0x%x 4" % first in log[load + 1]
        assert "(load and programming)" in caplog.text
