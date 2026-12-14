"""The reference accelerometer: what the shaker calibrates against.

The shaker knows nothing of the device that measures its motion. A
**reference** (or, in the use mode, a **check**) is any object that meets
:class:`ReferenceAccelerometer`, interface version
:data:`~.constants.REFERENCE_INTERFACE_VERSION`:

* ``interface_version`` - the version of this interface it was written to,
  ``"1"``;
* ``axis`` - the axis it reports, such as ``"z"``;
* ``capture(frequency_hz)`` - record the acceleration on that axis while the
  exciter runs at *frequency_hz*, and return an :class:`AccelerationCapture`.
  The reference chooses its own sample rate and count for the frequency;
  :func:`capture_settings` is the rule the bench's references follow;
* ``describe()`` - a JSON-ready dictionary saying what it is, for the
  instrument's identity and a calibration file. It may give ``mass_g``,
  ``uncertainty_pct`` and ``traceable`` (True only for a reference with a
  calibration traceable to a national standard; anything else is taken as
  not traceable);
* ``close()`` - release what it opened. It must not raise;
* ``restore_settings()`` - optional: put back what measuring changed on the
  device.

:func:`check_reference` checks an object against it when the shaker opens
one, and names what is missing.

A reference for a real device comes from a device plugin (#238): the plugin
registers a hook named :data:`REFERENCE_HOOK` that takes the bench file's
``reference`` options and returns a reference. The shaker's simulator has its
own (:class:`~.simulator.SimulatedReference`).

Traces to: SHAKER-FR-006, SHAKER-FR-012, SHAKER-ARC-001, SHAKER-DD-REFERENCE.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Any, Dict, Protocol, Tuple, runtime_checkable

from ...core.errors import ConfigurationError
from .constants import (
    CAPTURE_RATES_HZ,
    MIN_CAPTURE_S,
    REFERENCE_INTERFACE_VERSION,
    SAMPLES_RANGE,
)

__all__ = ["AccelerationCapture", "REFERENCE_HOOK", "ReferenceAccelerometer",
           "capture_settings", "check_reference"]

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


@runtime_checkable
class ReferenceAccelerometer(Protocol):
    """What the shaker needs of a reference (or a check): interface version 1."""

    interface_version: str
    axis: str

    def capture(self, frequency_hz: float) -> "AccelerationCapture":
        """Record the acceleration while the exciter runs at *frequency_hz*."""

    def describe(self) -> Dict[str, Any]:
        """What the reference is, JSON-ready."""

    def close(self) -> None:
        """Release what it opened; never raises."""


#: The members :func:`check_reference` requires, and whether each is called.
_MEMBERS = (("interface_version", False), ("axis", False), ("capture", True),
            ("describe", True), ("close", True))


def check_reference(reference: Any, where: str = "the reference") -> Any:
    """*reference*, if it meets :class:`ReferenceAccelerometer`.

    ``restore_settings`` is optional, but must be callable if present.

    :raises ConfigurationError: naming what is missing or not callable, or an
        interface version other than :data:`~.constants.REFERENCE_INTERFACE_VERSION`.
    """
    missing = [name for name, called in _MEMBERS
               if not hasattr(reference, name)
               or (called and not callable(getattr(reference, name)))]
    restore = getattr(reference, "restore_settings", None)
    if restore is not None and not callable(restore):
        missing.append("restore_settings")
    if missing:
        raise ConfigurationError(
            "%s (%s) does not meet the reference accelerometer interface: %s missing or "
            "not callable" % (where, type(reference).__name__, ", ".join(missing)))
    version = str(getattr(reference, "interface_version"))
    if version != REFERENCE_INTERFACE_VERSION:
        raise ConfigurationError(
            "%s is reference interface version %r; the shaker reads version %r"
            % (where, version, REFERENCE_INTERFACE_VERSION))
    return reference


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
