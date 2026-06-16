from __future__ import annotations

from datetime import datetime
from pathlib import Path
import tempfile
import unittest

from app.acquisition.simulator import SimulatorSource
from app.controller import AppController
from app.db.database import Database
from app.db.seed import seed_defaults
from app.engine.state_engine import StateEngine
from app.models import KettleSample


class FinalDesignTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db = Database(Path(self.temp_dir.name) / "test.db")
        seed_defaults(self.db)

    def tearDown(self) -> None:
        self.db.close()
        self.temp_dir.cleanup()

    def test_seed_contains_final_devices_and_materials(self) -> None:
        reactors = self.db.list_reactors()
        self.assertEqual(8, len(reactors))
        self.assertEqual(
            [
                "RC-25-1",
                "RC-25-2",
                "RC-25-3",
                "RC-25-4",
                "RC-25-5",
                "RC-5",
                "RC-5-1",
                "RC-5-2",
            ],
            [row["code"] for row in reactors],
        )
        self.assertEqual(12, len(self.db.list_materials()))

    def test_simulator_returns_all_reactors(self) -> None:
        samples = SimulatorSource().read_samples()
        self.assertEqual(8, len(samples))
        self.assertIn("RC-25-5", samples)
        self.assertIn("RC-5-2", samples)
        self.assertTrue(all(sample.comm_ok for sample in samples.values()))

    def test_state_engine_marks_weight_increase_as_feeding(self) -> None:
        engine = StateEngine(start_delta=0.5, start_hold=1)
        now = datetime.now()
        first = KettleSample("RC-25-1", "GROUP_25", 100.0, 90.0, sampled_at=now)
        engine.enrich({"RC-25-1": first})
        second = KettleSample("RC-25-1", "GROUP_25", 101.0, 90.0, sampled_at=now)
        engine.enrich({"RC-25-1": second})
        self.assertEqual("feeding", second.status)
        self.assertTrue(second.mixing)

    def test_recipe_round_trip(self) -> None:
        recipe_id = self.db.save_recipe(
            {
                "name": "测试配方",
                "reactors": ["RC-25-1", "RC-25-2"],
                "target_temp_min": 20,
                "target_temp_max": 90,
                "steps": [
                    {
                        "material_code": "H2O",
                        "target_weight_kg": 25,
                        "target_duration_sec": 300,
                        "tolerance_kg": 1,
                    }
                ],
            }
        )
        detail = self.db.recipe_detail(recipe_id)
        self.assertEqual("测试配方", detail["name"])
        self.assertEqual(["RC-25-1", "RC-25-2"], detail["reactors"])
        self.assertEqual("H2O", detail["steps"][0]["material_code"])
        self.assertEqual(25.0, detail["steps"][0]["cumulative_target_kg"])

    def test_demo_history_is_queryable(self) -> None:
        rows = self.db.query_minute_records(
            "RC-25-1", "2020-01-01 00:00:00", "2035-01-01 00:00:00"
        )
        self.assertGreaterEqual(len(rows), 180)

    def test_default_layout_contains_seven_normalized_inlet_anchors(self) -> None:
        anchors = AppController.DEFAULT_INLET_ANCHORS
        self.assertEqual(7, len(anchors))
        self.assertTrue(
            all(0 <= anchor["x"] <= 1 and 0 <= anchor["y"] <= 1 for anchor in anchors)
        )


if __name__ == "__main__":
    unittest.main()
