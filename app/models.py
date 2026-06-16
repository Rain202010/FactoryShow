"""Core domain models shared by acquisition, inference, persistence and UI."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Reactor:
    code: str
    display_group: str
    sort_order: int
    has_temperature: bool = True


@dataclass
class KettleSample:
    kettle_code: str
    display_group: str
    weight: float
    temperature: float | None
    material_code: str = ""
    status: str = "stable"
    comm_ok: bool = True
    sampled_at: datetime = datetime.min
    mixing: bool = False
    weight_delta: float = 0.0
    feed_elapsed_sec: int = 0
    quality: str = "good"


@dataclass(frozen=True)
class MinuteRecord:
    reactor_code: str
    recorded_minute: datetime
    weight_last: float | None
    weight_min: float | None
    weight_max: float | None
    weight_avg: float | None
    temperature_last: float | None
    temperature_min: float | None
    temperature_max: float | None
    temperature_avg: float | None
    sample_count: int
    good_sample_count: int
    communication_ratio: float
    inferred_state: str
    inferred_material_code: str | None


@dataclass(frozen=True)
class ManualRecord:
    """Compatibility model retained for the earlier Widgets prototype."""

    recorded_at: datetime
    display_group: str
    kettle_code: str
    weight: float
    temperature: float
    material_code: str
    status: str
