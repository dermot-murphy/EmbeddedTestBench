"""The shaker: an exciter on a frequency generator, regulated on a reference (#246).

An electrodynamic exciter driven by one channel of the PICO2 Test Board's
frequency generator, with a reference accelerometer on it. The driver sets
the frequency and amplitude, switches it on and off, regulates it in a closed
loop to a velocity RMS on the reference, and measures a calibration the loop
starts from. The reference comes from a device plugin; on ``sim://`` both the
exciter and the reference are simulated.

Traces to: SHAKER-FR-001 .. SHAKER-FR-012, SHAKER-NFR-001, SHAKER-ARC-001.
"""

from .calibration import Calibration, CalibrationPoint
from .constants import DEFAULT_AMP_MAX_PCT, DEFAULT_FREQ_RANGE_HZ, MODEL
from .reference import REFERENCE_HOOK, AccelerationCapture, capture_settings
from .shaker import Hold, Regulation, Shaker, ShakerLimitError
from .simulator import ExciterModel, SimulatedReference
from .vibration import Vibration, analyse, band_velocity_rms, fit_tone, velocity_rms_of_tone

__all__ = [
    "Shaker",
    "ShakerLimitError",
    "Regulation",
    "Hold",
    "Calibration",
    "CalibrationPoint",
    "AccelerationCapture",
    "REFERENCE_HOOK",
    "capture_settings",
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
