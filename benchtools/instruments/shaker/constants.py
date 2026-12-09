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

#: A calibration file's ``format`` and ``version``.
CALIBRATION_FORMAT = "etb-shaker-calibration"
CALIBRATION_VERSION = 1

#: What the loop can regulate: the tone at the drive frequency, or the
#: broadband velocity.
MEASURES = ("tone", "band")
