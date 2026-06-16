"""Filtered, hysteretic process-state inference from reactor weight samples."""

from __future__ import annotations

from collections import defaultdict, deque
from datetime import datetime
from statistics import median

from app.models import KettleSample


class StateEngine:
    def __init__(
        self,
        start_delta: float = 0.8,
        stop_delta: float = 0.2,
        start_hold: int = 3,
        stop_hold: int = 5,
    ) -> None:
        self.start_delta = start_delta
        self.stop_delta = stop_delta
        self.start_hold = start_hold
        self.stop_hold = stop_hold
        self._windows: dict[str, deque[float]] = defaultdict(lambda: deque(maxlen=8))
        self._states: dict[str, str] = {}
        self._feeding_votes: dict[str, int] = defaultdict(int)
        self._stable_votes: dict[str, int] = defaultdict(int)
        self._feed_started: dict[str, datetime] = {}

    def enrich(self, samples: dict[str, KettleSample]) -> dict[str, KettleSample]:
        for code, sample in samples.items():
            if not sample.comm_ok:
                sample.status = "offline"
                sample.mixing = False
                sample.quality = "bad"
                continue

            window = self._windows[code]
            previous = median(window) if window else sample.weight
            window.append(sample.weight)
            smoothed = median(window)
            delta = smoothed - previous
            sample.weight_delta = round(delta, 3)
            current = self._states.get(code, "stable")

            # The simulator may provide a process hint. Physical sources normally
            # provide "stable", so filtered weight remains the authoritative path.
            hinted = sample.status
            increase = delta >= self.start_delta or hinted == "feeding"
            decrease = delta <= -self.start_delta or hinted == "discharging"
            quiet = abs(delta) <= self.stop_delta and hinted == "stable"

            if increase:
                self._feeding_votes[code] += 1
                self._stable_votes[code] = 0
                if self._feeding_votes[code] >= self.start_hold or hinted == "feeding":
                    current = "feeding"
            elif decrease:
                self._feeding_votes[code] = 0
                self._stable_votes[code] = 0
                current = "discharging"
            elif quiet:
                self._stable_votes[code] += 1
                self._feeding_votes[code] = 0
                if self._stable_votes[code] >= self.stop_hold:
                    current = "stable"
            else:
                self._feeding_votes[code] = 0

            if current == "feeding":
                started = self._feed_started.setdefault(code, sample.sampled_at)
                sample.feed_elapsed_sec = max(
                    0, int((sample.sampled_at - started).total_seconds())
                )
            else:
                self._feed_started.pop(code, None)
                sample.feed_elapsed_sec = 0

            sample.status = current
            sample.mixing = current in {"feeding", "discharging"}
            sample.quality = "good"
            self._states[code] = current
        return samples
