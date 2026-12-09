"""Constants of the shaker driver: its defaults, its limits and its units.

Traces to: SHAKER-FR-002, SHAKER-FR-003, SHAKER-FR-005, SHAKER-DD-CONST.
"""

from __future__ import annotations

from typing import Tuple

__all__ = [
    "STANDARD_GRAVITY",
    "MODEL",
    "MANUFACTURER",
    "DEFAULT_CHANNEL",
    "DEFAULT_WAVE",
    "DEFAULT_AMP_MAX_PCT",
    "DEFAULT_FREQ_RANGE_HZ",
    "GENERATOR_FREQ_RANGE_HZ",
    "DEFAULT_ON_LIMIT_S",
    "ON_LIMIT_RANGE_S",
    "DEFAULT_SETTLE_S",
    "DEFAULT_TOLERANCE_PCT",
    "DEFAULT_MAX_ITERATIONS",
    "MAX_ITERATIONS_LIMIT",
    "DEFAULT_START_PCT",
    "MAX_STEP_RATIO",
    "MIN_AMPLITUDE_PCT",
    "NOISE_FLOOR_MM_S",
    "DEFAULT_BAND_LOW_HZ",
    "TONE_SEARCH",
    "TONE_STEPS",
    "CAPTURE_RATES_HZ",
    "MIN_CAPTURE_S",
    "SAMPLES_RANGE",
    "CALIBRATION_FORMAT",
    "CALIBRATION_VERSION",
    "MEASURES",
    "MODES",
    "DEFAULT_REPEATS",
    "MAX_REPEATS",
    "COVERAGE_PROBABILITY",
    "T95_TABLE",
    "T95_INFINITE",
    "DEFAULT_MAX_UNCERTAINTY_PCT",
    "DEFAULT_MAINS_HZ",
    "MAINS_BAND_HZ",
    "REFERENCE_INTERFACE_VERSION",
    "DEFAULT_CALIBRATION_MAX_AGE_DAYS",
    "DEFAULT_MASS_TOLERANCE_PCT",
]

#: Standard gravity, m/s^2 per g.
STANDARD_GRAVITY = 9.80665

MANUFACTURER = "Embedded Test Bench"
MODEL = "Shaker"

#: The PICO2 Test Board's generator channel the bench's exciter is wired to.
DEFAULT_CHANNEL = 2

#: The only waveform the driver generates: the loop regulates one tone.
DEFAULT_WAVE = "sine"

#: Highest ``amp`` setting, in percent of the generator's full scale, when the
#: bench names none. Kepler's open-loop shaker specifications use 50 %.
DEFAULT_AMP_MAX_PCT = 50.0

#: Frequencies the driver drives when the bench names none, in hertz.
DEFAULT_FREQ_RANGE_HZ: Tuple[float, float] = (10.0, 200.0)

#: What the PICO2 Test Board's generator accepts, in hertz (``FGEN_FREQ_*``).
GENERATOR_FREQ_RANGE_HZ: Tuple[float, float] = (10.0, 12000.0)

#: Seconds a start lets the exciter run before the generator stops by itself,
#: so a host that is lost does not leave it shaking (``cycles``).
DEFAULT_ON_LIMIT_S = 600.0
ON_LIMIT_RANGE_S: Tuple[float, float] = (1.0, 3600.0)

#: Seconds from a start to a measurement, for the exciter to settle.
DEFAULT_SETTLE_S = 2.0

#: The loop's tolerance on the target, in percent of it.
DEFAULT_TOLERANCE_PCT = 5.0

#: Measurements the loop makes before it gives up.
DEFAULT_MAX_ITERATIONS = 8
MAX_ITERATIONS_LIMIT = 20

#: Where the loop starts with no calibration for the frequency, in percent of
#: the amplitude limit.
DEFAULT_START_PCT = 25.0

#: The most one step of the loop may change the amplitude, as a ratio.
MAX_STEP_RATIO = 2.0

#: The smallest ``amp`` the loop sets, in percent.
MIN_AMPLITUDE_PCT = 0.5

#: A tone below this velocity, in mm/s RMS, is taken as noise, not a response.
NOISE_FLOOR_MM_S = 0.05

#: The lower edge of the broadband velocity's band, in hertz; the upper edge is
#: half the capture's sample rate.
DEFAULT_BAND_LOW_HZ = 2.0

#: The tone is looked for within this fraction of the drive frequency either
#: side, in this many steps, because the reference's clock is not the
#: generator's.
TONE_SEARCH = 0.005
TONE_STEPS = 21

#: Sample rates a reference is asked for when it can choose, in hertz, and the
#: shortest capture and the sample counts allowed.
CAPTURE_RATES_HZ: Tuple[int, ...] = (50, 100, 200, 400, 800, 1600, 3200)
MIN_CAPTURE_S = 5.0
SAMPLES_RANGE: Tuple[int, int] = (1024, 16384)

#: The version of the reference accelerometer interface (:mod:`.reference`):
#: a reference's ``interface_version`` must be this.
REFERENCE_INTERFACE_VERSION = "1"

#: A calibration file's ``format`` and ``version``. Version 1 files (before
#: the two modes) carry no uncertainty and are refused: recalibrate.
CALIBRATION_FORMAT = "etb-shaker-calibration"
CALIBRATION_VERSION = 2

#: What the loop can regulate: the tone at the drive frequency, or the
#: broadband velocity.
MEASURES = ("tone", "band")

#: The shaker's two modes. ``calibration``: a reference accelerometer is on the
#: exciter and the driver measures with it. ``use``: the device under test is on
#: the exciter, there is no reference, and the driver sets the amplitude for a
#: velocity from a calibration, open loop.
MODES = ("calibration", "use")

#: Times a calibration measures its whole grid, so that the scatter between
#: passes gives the repeatability; and the most allowed.
DEFAULT_REPEATS = 2
MAX_REPEATS = 10

#: The coverage probability of the uncertainty a calibration states. The
#: coverage factor is Student's t at this probability for the fit's effective
#: degrees of freedom (Welch-Satterthwaite), not a fixed 2.
COVERAGE_PROBABILITY = 0.95

#: Two-sided Student t at 95 % for 1 to 30 degrees of freedom, then 40, 60 and
#: 120; :data:`T95_INFINITE` beyond.
T95_TABLE: Tuple[Tuple[float, float], ...] = (
    (1, 12.706), (2, 4.303), (3, 3.182), (4, 2.776), (5, 2.571), (6, 2.447),
    (7, 2.365), (8, 2.306), (9, 2.262), (10, 2.228), (11, 2.201), (12, 2.179),
    (13, 2.160), (14, 2.145), (15, 2.131), (16, 2.120), (17, 2.110), (18, 2.101),
    (19, 2.093), (20, 2.086), (21, 2.080), (22, 2.074), (23, 2.069), (24, 2.064),
    (25, 2.060), (26, 2.056), (27, 2.052), (28, 2.048), (29, 2.045), (30, 2.042),
    (40, 2.021), (60, 2.000), (120, 1.980))
T95_INFINITE = 1.960

#: The largest expanded uncertainty, in percent, a frequency may have and still
#: be set from in the use mode, when the bench names no other. A fit above it
#: is not calibrated for use.
DEFAULT_MAX_UNCERTAINTY_PCT = 10.0

#: The mains frequency, in hertz, when the bench names no other (UK: 50 Hz);
#: 0 for none. A drive within :data:`MAINS_BAND_HZ` of a multiple of it may beat
#: with mains pick-up: refused in the use mode, warned of in the calibration mode.
DEFAULT_MAINS_HZ = 50.0
MAINS_BAND_HZ = 2.0

#: Days a calibration is valid for when the bench names no other.
DEFAULT_CALIBRATION_MAX_AGE_DAYS = 90.0

#: How far the mounted mass may differ from the calibration's, in percent of
#: the calibration's, before a setting warns that the calibration may not hold.
DEFAULT_MASS_TOLERANCE_PCT = 20.0
