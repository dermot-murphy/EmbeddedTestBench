"""The gdb backend's flash time includes the GDB Server's programming (#472).

Traces to: SWE4-UT-JLINK, JLINK-FR-020.
"""

from __future__ import annotations

import pytest

from benchtools.instruments.jlink import probe as probe_module


class TestFlashTime:
    """Timed through a read of the first bytes loaded and the symbol load."""

    def test_the_flash_time_includes_the_programming(self, probe, caplog):
        """The GDB Server programs the flash after 'load' returns: 0.20 s
        logged for 823 200 bytes on 5C168B, the symbol load after it 28.1 s
        (#472). A read of the first bytes loaded follows 'load' straight away,
        and the time runs on through the symbol load."""
        simulator = probe.session.transport.responder
        with caplog.at_level("INFO"):
            result = probe.flash(verify=False)
        log = simulator.command_log
        load = max(i for i, c in enumerate(log) if '"load' in c)
        first = min(address for address, _size in result.sections.values())
        assert "-data-read-memory-bytes 0x%x 4" % first in log[load + 1]
        assert "(load, programming and symbols)" in caplog.text

    def test_the_time_runs_through_the_symbol_load(self, probe, monkeypatch):
        """On 5C168B the 28.1 s went to the "-file-exec-and-symbols" after
        'load' (#472), so a symbol load that takes the time is counted."""
        clock = {"now": 100.0}
        monkeypatch.setattr(probe_module.time, "monotonic", lambda: clock["now"])
        original = probe.load_symbols

        def slow_symbol_load(path):
            clock["now"] += 28.1
            return original(path)

        monkeypatch.setattr(probe, "load_symbols", slow_symbol_load)
        result = probe.flash("C:/images/release.hex", verify=False, timeout=1.0)
        assert result.seconds == pytest.approx(28.1)
