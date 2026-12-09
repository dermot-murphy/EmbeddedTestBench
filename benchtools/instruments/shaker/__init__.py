"""The shaker: an exciter on a frequency generator, calibrated then used open loop (#246).

An electrodynamic exciter driven by one channel of the PICO2 Test Board's
frequency generator. It holds one sensor. In the calibration mode a reference
accelerometer from a device plugin is on it, and the driver measures velocity
against the generator's amplitude and saves a calibration with its
uncertainty; the closed loop is a calibration aid. In the use mode the device
under test is on it and there is no reference: the driver sets the amplitude
for a velocity from the calibration, open loop, at any frequency within the
bench's limits, with its expected deviation (``expect``). A calibration is relative to
its reference; one made against a product sensor is not traceable, and says
so. On ``sim://`` the exciter and
the accelerometer are simulated.

Traces to: SHAKER-FR-001 .. SHAKER-FR-013, SHAKER-NFR-001, SHAKER-ARC-001.
"""

from .calibration import Calibration, CalibrationPoint, CalibrationRangeError, Fit
from .constants import DEFAULT_AMP_MAX_PCT, DEFAULT_FREQ_RANGE_HZ, MODEL
from .reference import (
    REFERENCE_HOOK,
    AccelerationCapture,
    ReferenceAccelerometer,
    capture_settings,
    check_reference,
)
from .expectation import Expectation, expectation_for
from .shaker import Hold, Regulation, Setting, Shaker, ShakerLimitError
from .simulator import ExciterModel, SimulatedReference
from .vibration import Vibration, analyse, band_velocity_rms, fit_tone, velocity_rms_of_tone

__all__ = [
    "Shaker",
    "ShakerLimitError",
    "Regulation",
    "Hold",
    "Setting",
    "Expectation",
    "expectation_for",
    "Calibration",
    "CalibrationPoint",
    "CalibrationRangeError",
    "Fit",
    "AccelerationCapture",
    "REFERENCE_HOOK",
    "ReferenceAccelerometer",
    "capture_settings",
    "check_reference",
    "ExciterModel",
    "SimulatedReference",
    "Vibration",
    "analyse",
    "band_velocity_rms",
    "fit_tone",
    "velocity_rms_of_tone",
    "MODEL",
    "DEFAULT_AMP_MAX_PCT",
    "DEFAULT_FREQ_RANGE_HZ",
]
