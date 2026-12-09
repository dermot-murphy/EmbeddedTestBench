"""The reference accelerometer: what the shaker regulates against.

The shaker knows nothing of the device that measures its motion. A
**reference** is any object with:

* ``axis`` - the axis it reports, such as ``"z"``;
* ``capture(frequency_hz)`` - record the acceleration on that axis while the
  exciter runs at *frequency_hz*, and return an :class:`AccelerationCapture`.
  The reference chooses its own sample rate and count for the frequency;
  :func:`capture_settings` is the rule the bench's references follow;
* ``describe()`` - a JSON-ready dictionary saying what it is, for the
  instrument's identity and a calibration file;
* ``close()`` - release what it opened. It must not raise.

A reference for a real device comes from a device plugin (#238): the plugin
registers a hook named :data:`REFERENCE_HOOK` that takes the bench file's
``reference`` options and returns a reference. The shaker's simulator has its
own (:class:`~.simulator.SimulatedReference`).

Traces to: SHAKER-FR-006, SHAKER-FR-012, SHAKER-ARC-001, SHAKER-DD-REFERENCE.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Any, Dict, Tuple

from ...core.errors import ConfigurationError
from .constants import CAPTURE_RATES_HZ, MIN_CAPTURE_S, SAMPLES_RANGE

__all__ = ["AccelerationCapture", "REFERENCE_HOOK", "capture_settings"]

#: The hook a device plugin registers to provide a reference accelerometer.
REFERENCE_HOOK = "reference_accelerometer"


@dataclass(frozen=True)
class AccelerationCapture:
    """Acceleration samples on one axis, as a reference recorded them.

    :param samples: Acceleration in g, one per sample, evenly spaced.
    :param rate_hz: Sample rate, in hertz.
    :param axis: The axis, such as ``"z"``.
    :param range_g: The full-scale range the samples were taken at, in g.
    :param details: What else the reference reported, JSON-ready: its own
        figures, the settings it used.
    """

    samples: Tuple[float, ...]
    rate_hz: float
    axis: str = "z"
    range_g: float = 0.0
    details: Dict[str, Any] = field(default_factory=dict)

    @property
    def duration_s(self) -> float:
        """Seconds the capture covers."""
        return len(self.samples) / self.rate_hz if self.rate_hz else 0.0


def capture_settings(frequency_hz: float, rates=CAPTURE_RATES_HZ,
                     min_seconds: float = MIN_CAPTURE_S,
                     samples_range=SAMPLES_RANGE) -> Tuple[int, int]:
    """The sample rate and count to capture a tone at *frequency_hz*.

    The rate is the lowest of *rates* at least ten times the frequency and at
    least 200 Hz, so the tone is well inside the band and a 10 Hz tone has 20
    samples a cycle. The count is the smallest power of two in *samples_range*
    covering *min_seconds*, or the largest allowed.

    :raises ConfigurationError: if no rate is ten times the frequency.
    """
    wanted = max(10.0 * float(frequency_hz), 200.0)
    usable = [rate for rate in sorted(rates) if rate >= wanted]
    if not usable:
        raise ConfigurationError(
            "a %g Hz tone needs a sample rate of %g Hz or more; the highest is %g Hz"
            % (frequency_hz, wanted, max(rates)))
    rate = usable[0]
    low, high = samples_range
    count = low
    while count < high and count / rate < min_seconds:
        count *= 2
    return rate, int(min(count, high))


def rms(values) -> float:
    """The root mean square of *values*, 0 for none."""
    values = list(values)
    return math.sqrt(sum(value * value for value in values) / len(values)) if values else 0.0
