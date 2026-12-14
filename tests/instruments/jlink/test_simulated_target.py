"""A simulated probe wired to a simulated sensor holds that sensor's ID (#471).

Traces to: SWE4-UT-JLINK, JLINK-FR-090.
"""

from __future__ import annotations

import pytest

from benchtools.core.errors import ConfigurationError
from benchtools.instruments.jlink import JLinkProbe


class TestSimulatedTargetIdentity:
    """A simulated probe on a simulated sensor holds that sensor's ID in its
    UICR, so a guard comparing it with the sensor over BLE agrees (#471)."""

    def test_the_uicr_holds_the_target_sensor_id(self):
        probe = JLinkProbe.connect("sim://", simulated_target="kepler-5C1712")
        try:
            assert probe.read_u8(0x10001080) == 0
            assert probe.read_integer(0x10001081, 3, byteorder="big") == 0x5C1712
        finally:
            probe.close()

    def test_without_a_target_the_generic_identity_is_kept(self):
        """0x0A1B2C, which specs/sensor_bringup.yaml finds over the air."""
        probe = JLinkProbe.connect("sim://")
        try:
            assert probe.read_integer(0x10001081, 3, byteorder="big") == 0x0A1B2C
        finally:
            probe.close()

    def test_an_unknown_target_is_refused(self):
        with pytest.raises(ConfigurationError, match="no simulated target"):
            JLinkProbe.connect("sim://", simulated_target="kepler-FFFFFF")
