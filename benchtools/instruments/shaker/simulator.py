"""A simulated exciter and reference accelerometer, for the shaker's ``sim://``.

On ``sim://`` the shaker drives a simulated PICO2 Test Board, and its
reference is :class:`SimulatedReference`: it asks that board, as the real
reference would feel it, what the channel is generating (``routine freq
results`` and ``rd amp``), and returns the acceleration an exciter
(:class:`ExciterModel`) would give, with noise. Nothing in the loop or the
calibration can tell it from hardware but the numbers.

The model is deliberately not proportional, so the loop has to iterate:

* the generator's output follows the bend measured on the PICO2 Test Board's
  DAC (ETB-PICO2-UM §5.3): 50 % gives 43 % of full output;
* the exciter is a resonance near 20 Hz, Q 3, as Kepler's open-loop shaker
  runs show (peak near 20 Hz at 50 %), whose frequency falls as the drive
  rises (a softening suspension), so the gain at one frequency depends on
  the amplitude;
* the reference adds a second harmonic, white noise and the quantisation of
  a +/-16 g, 16-bit accelerometer, and its clock runs 50 ppm fast.

Traces to: SHAKER-FR-010, SHAKER-DD-SIMULATOR.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from typing import Any, Dict, Optional

from .reference import AccelerationCapture, capture_settings

__all__ = ["ExciterModel", "SimulatedReference"]

#: The PICO2 Test Board's DAC output against ``amp``, as a fraction of full
#: output, measured at 1 kHz (ETB-PICO2-UM §5.3).
_DAC_BEND = ((0.0, 0.0), (10.0, 0.074), (20.0, 0.151), (30.0, 0.237), (40.0, 0.328),
             (50.0, 0.428), (60.0, 0.534), (70.0, 0.643), (80.0, 0.759),
             (90.0, 0.882), (100.0, 1.0))


@dataclass
class ExciterModel:  # pylint: disable=too-many-instance-attributes
    """The acceleration an exciter gives for a generator setting.

    :param gain_g: Acceleration well above resonance at full output, g peak.
    :param resonance_hz: The resonance at no drive.
    :param q: The resonance's quality factor.
    :param softening: How far the resonance falls at full output, a fraction.
    :param harmonic: Second harmonic, as a fraction of the fundamental.
    :param noise_g: White noise on the reference, g RMS.
    :param range_g: The reference's full scale, g.
    :param clock_error: The reference's clock error, a fraction (positive is fast).
    """

    gain_g: float = 0.27
    resonance_hz: float = 20.0
    q: float = 3.0
    softening: float = 0.08
    harmonic: float = 0.03
    noise_g: float = 0.004
    range_g: float = 16.0
    clock_error: float = 50e-6

    @staticmethod
    def output(amplitude_pct: float) -> float:
        """The generator's output for *amplitude_pct*, a fraction of full output."""
        amplitude = min(max(float(amplitude_pct), 0.0), 100.0)
        for (x0, y0), (x1, y1) in zip(_DAC_BEND, _DAC_BEND[1:]):
            if amplitude <= x1:
                return y0 + (y1 - y0) * (amplitude - x0) / (x1 - x0)
        return 1.0

    def acceleration_g(self, frequency_hz: float, amplitude_pct: float) -> float:
        """Peak acceleration in g of the fundamental."""
        drive = self.output(amplitude_pct)
        if drive <= 0 or frequency_hz <= 0:
            return 0.0
        resonance = self.resonance_hz * (1.0 - self.softening * drive)
        ratio = frequency_hz / resonance
        response = ratio * ratio / math.hypot(1.0 - ratio * ratio, ratio / self.q)
        return self.gain_g * drive * response


class SimulatedReference:
    """A reference accelerometer on a simulated exciter.

    :param generator: The PICO2 Test Board driving the exciter (simulated).
    :param channel: Its channel wired to the exciter.
    :param model: The exciter.
    :param seed: Seed of the noise, so a test is repeatable.
    :param axis: The axis reported.
    """

    #: The reference interface version this meets (:mod:`.reference`).
    interface_version = "1"

    def __init__(self, generator, channel: int, model: Optional[ExciterModel] = None,
                 seed: Optional[int] = 246, axis: str = "z") -> None:
        self.generator = generator
        self.channel = int(channel)
        self.model = model or ExciterModel()
        self.axis = axis
        self._random = random.Random(seed)
        self.captures = 0

    def _drive(self):
        """What the channel is generating: (frequency, amp) or None."""
        status = self.generator.freq_status(self.channel)
        if status.status != "Running" or status.wave != "sine" or not status.frequency:
            return None
        return float(status.frequency), float(self.generator.rd("amp", self.channel))

    def capture(self, frequency_hz: float) -> AccelerationCapture:  # pylint: disable=too-many-locals  # one model, written out
        """Acceleration on the axis, settings chosen for *frequency_hz*."""
        rate, count = capture_settings(frequency_hz)
        drive = self._drive()
        model = self.model
        peak = model.acceleration_g(*drive) if drive else 0.0
        tone = drive[0] if drive else 0.0
        phase = self._random.uniform(0.0, 2.0 * math.pi)
        step = 1.0 / (rate * (1.0 + model.clock_error))
        lsb = model.range_g / 32768.0
        samples = []
        for index in range(count):
            moment = index * step
            value = peak * math.sin(2 * math.pi * tone * moment + phase)
            value += model.harmonic * peak * math.sin(4 * math.pi * tone * moment)
            value += self._random.gauss(0.0, model.noise_g)
            counts = max(-32768, min(32767, int(round(value / lsb))))
            samples.append(counts * lsb)
        self.captures += 1
        return AccelerationCapture(tuple(samples), float(rate), self.axis, model.range_g,
                                   {"simulated": True, "rate_hz": rate, "samples": count})

    def describe(self) -> Dict[str, Any]:
        """What this reference is."""
        return {"kind": "simulated", "axis": self.axis, "range_g": self.model.range_g,
                "traceable": False}

    def close(self) -> None:
        """Nothing to release."""
