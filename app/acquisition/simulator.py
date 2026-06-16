"""Eight-reactor simulation source used before physical Modbus commissioning."""

from __future__ import annotations

import math
import time
from datetime import datetime

from app.acquisition.base import AcquisitionSource
from app.models import KettleSample, Reactor


GROUP_25 = "GROUP_25"
GROUP_5 = "GROUP_5"

GROUP_MATERIALS: dict[str, tuple[str, ...]] = {
    GROUP_25: (
        "SO4",
        "H2O",
        "LIQUID_2_1",
        "LIQUID_2_2",
        "AGENT_2",
        "SMS_9",
        "SMS_3",
        "LEMON_YG",
        "SMS1_200",
        "SMS2_200",
    ),
    GROUP_5: ("AL_OH_3", "H2O", "H2SO4"),
}

REACTORS: tuple[Reactor, ...] = (
    Reactor("RC-25-1", GROUP_25, 1),
    Reactor("RC-25-2", GROUP_25, 2),
    Reactor("RC-25-3", GROUP_25, 3),
    Reactor("RC-25-4", GROUP_25, 4),
    Reactor("RC-25-5", GROUP_25, 5),
    Reactor("RC-5", GROUP_5, 1),
    Reactor("RC-5-1", GROUP_5, 2),
    Reactor("RC-5-2", GROUP_5, 3),
)


class SimulatorSource(AcquisitionSource):
    """Generates deterministic filling, stable and discharge periods."""

    def __init__(self) -> None:
        self.started = time.monotonic()
        self.base_weights = {
            reactor.code: 870.0 + index * 42 for index, reactor in enumerate(REACTORS)
        }
        self.base_temps = {
            reactor.code: 86.0 + index * 1.8 for index, reactor in enumerate(REACTORS)
        }

    def read_samples(self) -> dict[str, KettleSample]:
        now = datetime.now()
        elapsed = time.monotonic() - self.started
        samples: dict[str, KettleSample] = {}
        for index, reactor in enumerate(REACTORS):
            local_time = elapsed + index * 7.5
            cycle_position = local_time % 54.0
            materials = GROUP_MATERIALS[reactor.display_group]
            material_index = int(local_time // 54.0 + index) % len(materials)
            material = materials[material_index]

            if cycle_position < 24:
                status = "feeding"
                process_weight = cycle_position * (1.25 + index * 0.04)
            elif cycle_position < 42:
                status = "stable"
                process_weight = 24 * (1.25 + index * 0.04)
            else:
                status = "discharging"
                process_weight = max(
                    0.0,
                    24 * (1.25 + index * 0.04)
                    - (cycle_position - 42) * (2.5 + index * 0.05),
                )

            noise = math.sin(elapsed * 1.7 + index) * 0.08
            weight = self.base_weights[reactor.code] + process_weight + noise
            temperature = (
                self.base_temps[reactor.code]
                + math.sin(elapsed * 0.08 + index * 0.55) * 5.5
                + (2.0 if status == "feeding" else 0.0)
            )
            samples[reactor.code] = KettleSample(
                kettle_code=reactor.code,
                display_group=reactor.display_group,
                weight=round(weight, 2),
                temperature=round(temperature, 2),
                material_code=material,
                status=status,
                comm_ok=True,
                sampled_at=now,
            )
        return samples
