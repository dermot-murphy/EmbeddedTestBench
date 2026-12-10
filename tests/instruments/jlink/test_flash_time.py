"""The gdb backend's flash time includes the GDB Server's programming (#472).

Traces to: SWE4-UT-JLINK, JLINK-FR-020.
"""

from __future__ import annotations

import pytest

from benchtools.instruments.jlink import probe as probe_module


class TestFlashTime:
    """Timed through the symbol load, where the GDB Server programs."""

    def test_a_flash_of_the_image_held_says_its_time_is_the_load(self, probe, caplog):
        """With no path there is no symbol load after 'load', so the time is
        the load's alone, and the log says so rather than claim the
        programming (#472)."""
        with caplog.at_level("INFO"):
            probe.flash(verify=False)
        assert "(load only; the GDB Server may program the flash" in caplog.text

    def test_the_time_runs_through_the_symbol_load(self, probe, monkeypatch, caplog):
        """On 5C1712 on 2026-12-10 the 27.96 s went to the
        "-file-exec-and-symbols" after 'load' (#472), so a symbol load that
        takes the time is counted, and the log says so."""
        clock = {"now": 100.0}
        monkeypatch.setattr(probe_module.time, "monotonic", lambda: clock["now"])
        original = probe.load_symbols

        def slow_symbol_load(path):
            clock["now"] += 28.1
            return original(path)

        monkeypatch.setattr(probe, "load_symbols", slow_symbol_load)
        with caplog.at_level("INFO"):
            result = probe.flash("C:/images/release.hex", verify=False, timeout=1.0)
        assert result.seconds == pytest.approx(28.1)
        assert "(load, programming and symbols)" in caplog.text

    def test_no_read_goes_between_load_and_the_symbol_load(self, probe):
        """On hardware the GDB Server answered a read after 'load' from its
        cache in 0.01 s and programmed at the symbol load (#472, 2026-12-10),
        so 'flash' sends nothing between the two."""
        log = probe.session.transport.responder.command_log
        probe.flash("C:/images/release.hex", verify=False, timeout=1.0)
        load = max(i for i, command in enumerate(log) if '"load ' in command)
        symbols = min(i for i, command in enumerate(log)
                      if i > load and "-file-exec-and-symbols" in command)
        assert symbols == load + 1, log[load:symbols + 1]
