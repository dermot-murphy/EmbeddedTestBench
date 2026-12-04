"""GDB's view of the core after ``monitor`` commands: design rule J1 (#396).

Traces to: SWE4-UT-JLINK, SWE4-UT-GDBSESSION, JLINK-FR-002.

A buffered stop and a refused ``monitor go``: #428.
"""

from __future__ import annotations

import pytest

from benchtools.core.errors import ConfigurationError
from benchtools.instruments.jlink.constants import HaltReason
from benchtools.instruments.jlink.gdbmi import parse_line

from .conftest import START_LOCATION

from .test_session import session_for


@pytest.mark.parametrize("command", ["version", "flash erase", "halt"])
def test_every_monitor_command_flushes_gdb_s_register_cache(probe, command):
    """Rule J1 holds for a caller's own command too, not only reset."""
    log = probe.session.transport.responder.command_log
    probe.monitor(command)
    sent = max(i for i, c in enumerate(log) if "monitor %s" % command in c)
    assert any("maintenance flush register-cache" in c for c in log[sent + 1:])


def test_a_running_record_marks_the_core_running(probe):
    """GDB's *running record is followed, not only the driver's own calls."""
    assert probe.is_halted
    probe.session._file(  # pylint: disable=protected-access  # inject GDB's record
        parse_line('*running,thread-id="all"')
    )
    assert not probe.is_halted
    probe.session._file(  # pylint: disable=protected-access
        parse_line('*stopped,reason="signal-received"')
    )
    assert probe.is_halted


def test_the_session_reports_the_last_run_record_once():
    instance, _ = session_for({
        "-exec-continue": '{t}^running\n*running,thread-id="all"\n(gdb)',
    })
    assert instance.take_exec_state() is None
    instance.execute("-exec-continue")
    assert instance.take_exec_state() == "running"
    assert instance.take_exec_state() is None


def test_a_halt_after_a_buffered_breakpoint_stop_reports_the_breakpoint(probe):
    """A core already stopped at a breakpoint reports that stop (#428, F3).

    The breakpoint is hit while the driver is not looking, so its ``*stopped``
    record waits in the session. ``halt()`` then reports that stop, with its
    breakpoint number, not a made-up ``signal-received``.
    """
    entry = probe.set_breakpoint(START_LOCATION)
    probe.run()
    assert probe.is_halted  # the *stopped record has arrived
    info = probe.halt()
    assert info.reason is HaltReason.BREAKPOINT
    assert info.breakpoint_number == entry.number
    assert info.function == "sensor_start"


def test_a_buffered_stop_is_reported_once(probe):
    """The second halt reports the core where it is, not the old stop again."""
    probe.set_breakpoint(START_LOCATION)
    probe.run()
    probe.halt()
    info = probe.halt()
    assert info.reason is HaltReason.SIGNAL
    assert info.breakpoint_number is None


def test_a_monitor_command_discards_a_buffered_stop(probe):
    """After a reset the old breakpoint stop no longer describes the core."""
    probe.set_breakpoint(START_LOCATION)
    probe.run()
    assert probe.is_halted
    probe.reset(halt=True)
    info = probe.halt()
    assert info.reason is HaltReason.SIGNAL
    assert info.breakpoint_number is None


@pytest.mark.parametrize("command", ["go", "g", " GO "])
def test_monitor_go_is_refused(probe, command):
    """GDB never sees ``monitor go``, so the driver refuses it (#428, F4)."""
    log = probe.session.transport.responder.command_log
    sent = len(log)
    with pytest.raises(ConfigurationError, match=r"run\(\)"):
        probe.monitor(command)
    assert not any("monitor" in c for c in log[sent:])
    assert probe.is_halted
