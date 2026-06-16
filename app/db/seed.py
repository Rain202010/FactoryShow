"""Idempotent default configuration for the final eight-reactor design."""

from __future__ import annotations

from datetime import datetime, timedelta
import math

from app.db.database import Database


GROUPS = [
    ("GROUP_25", "1-5号反应釜", 1, 1),
    ("GROUP_5", "1-3号反应釜", 2, 1),
]

REACTORS = [
    ("RC-25-1", "RC-25-1", "GROUP_25", 1, 1),
    ("RC-25-2", "RC-25-2", "GROUP_25", 2, 1),
    ("RC-25-3", "RC-25-3", "GROUP_25", 3, 1),
    ("RC-25-4", "RC-25-4", "GROUP_25", 4, 1),
    ("RC-25-5", "RC-25-5", "GROUP_25", 5, 1),
    ("RC-5", "RC-5", "GROUP_5", 1, 1),
    ("RC-5-1", "RC-5-1", "GROUP_5", 2, 1),
    ("RC-5-2", "RC-5-2", "GROUP_5", 3, 1),
]

MATERIALS = [
    ("SO4", "SO₄", "", "SO4", "#8D7BD8", 1),
    ("H2O", "H₂O", "水", "H2O", "#62A9EA", 2),
    ("LIQUID_2_1", "2号液体①", "", "", "#9AC394", 3),
    ("LIQUID_2_2", "2号液体②", "", "", "#E9B65E", 4),
    ("AGENT_2", "2号物剂", "", "", "#D9859F", 5),
    ("SMS_9", "SMS-9", "", "", "#70C7D9", 6),
    ("SMS_3", "SMS-3", "", "", "#EA906A", 7),
    ("LEMON_YG", "柠檬YG", "", "", "#A99CCF", 8),
    ("SMS1_200", "SMS1-200", "", "", "#AFC997", 9),
    ("SMS2_200", "SMS2-200", "", "", "#84AFE0", 10),
    ("AL_OH_3", "Al(OH)₃", "氢氧化铝", "Al(OH)3", "#7B63C8", 11),
    ("H2SO4", "H₂SO₄", "硫酸", "H2SO4", "#638D63", 12),
]

TANKS = [
    ("TANK-01", "原料罐1", "SO4", "GROUP_25", "tank", "", 1),
    ("TANK-02", "原料罐2", "H2O", "GROUP_25", "tank", "", 2),
    ("TANK-03", "原料罐3", "LIQUID_2_1", "GROUP_25", "previous_process", "来源于上一程序", 3),
    ("TANK-04", "原料罐4", "LIQUID_2_2", "GROUP_25", "previous_process", "来源于上一程序", 4),
    ("TANK-05", "原料罐5", "AGENT_2", "GROUP_25", "previous_process", "来源于上一程序", 5),
    ("TANK-06", "原料罐6", "SMS_9", "GROUP_25", "tank", "", 6),
    ("TANK-07", "原料罐7", "SMS_3", "GROUP_25", "tank", "", 7),
    ("TANK-08", "原料罐8", "LEMON_YG", "GROUP_25", "tank", "", 8),
    ("TANK-09", "原料罐9", "SMS1_200", "GROUP_25", "tank", "", 9),
    ("TANK-10", "原料罐10", "SMS2_200", "GROUP_25", "tank", "", 10),
    ("TANK-A", "原料罐1", "AL_OH_3", "GROUP_5", "tank", "", 1),
    ("TANK-B", "原料罐2", "H2O", "GROUP_5", "tank", "", 2),
    ("TANK-C", "原料罐3", "H2SO4", "GROUP_5", "tank", "", 3),
]


def seed_defaults(db: Database) -> None:
    now = datetime.now().isoformat(timespec="seconds")
    db.execute_many(
        """
        INSERT OR IGNORE INTO reactor_groups(code, display_name, sort_order, enabled)
        VALUES (?, ?, ?, ?)
        """,
        GROUPS,
    )
    db.execute_many(
        """
        INSERT OR IGNORE INTO materials_v2(
            code, display_name, chinese_name, chemical_formula,
            color_hex, sort_order
        ) VALUES (?, ?, ?, ?, ?, ?)
        """,
        MATERIALS,
    )
    group_ids = {
        row["code"]: row["id"] for row in db.query("SELECT id, code FROM reactor_groups")
    }
    db.execute_many(
        """
        INSERT OR IGNORE INTO reactors(
            code, display_name, group_id, sort_order, has_temperature
        ) VALUES (?, ?, ?, ?, ?)
        """,
        [
            (code, name, group_ids[group_code], order, has_temp)
            for code, name, group_code, order, has_temp in REACTORS
        ],
    )
    material_ids = {
        row["code"]: row["id"] for row in db.query("SELECT id, code FROM materials_v2")
    }
    db.execute_many(
        """
        INSERT OR IGNORE INTO material_tanks(
            code, display_name, material_id, monitor_group_code,
            source_type, source_label, sort_order
        ) VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        [
            (code, name, material_ids[material], group, source_type, source_label, order)
            for code, name, material, group, source_type, source_label, order in TANKS
        ],
    )
    _seed_recipes(db, now)
    _seed_runtime_config(db, now)
    _seed_demo_history(db)
    db.upsert_setting("acquisition_interval_ms", "1000", "实时采样周期")
    db.upsert_setting("history_interval_sec", "60", "历史记录周期")
    db.upsert_setting("simulation_enabled", "true", "使用模拟数据源")
    db.upsert_setting("export_enabled", "true", "显示CSV导出")


def _seed_recipes(db: Database, now: str) -> None:
    defaults = [
        ("RECIPE_2", "2号", 80.0, 90.0),
        ("RC_4C", "RC-4C", 20.0, 110.0),
        ("RC_4C3", "RC-4C3", 10.0, 40.0),
    ]
    db.execute_many(
        """
        INSERT OR IGNORE INTO recipes(
            code, name, version, target_temp_min, target_temp_max,
            enabled, created_at, updated_at
        ) VALUES (?, ?, 1, ?, ?, 1, ?, ?)
        """,
        [(code, name, low, high, now, now) for code, name, low, high in defaults],
    )
    if db.query("SELECT id FROM recipe_steps LIMIT 1"):
        return
    recipe_ids = {row["code"]: row["id"] for row in db.query("SELECT id, code FROM recipes")}
    material_ids = {
        row["code"]: row["id"] for row in db.query("SELECT id, code FROM materials_v2")
    }
    reactor_ids = {row["code"]: row["id"] for row in db.query("SELECT id, code FROM reactors")}
    assignments = {
        "RECIPE_2": list(reactor_ids),
        "RC_4C": ["RC-25-1", "RC-25-2", "RC-25-4", "RC-25-5"],
        "RC_4C3": ["RC-25-3"],
    }
    for recipe_code, reactors in assignments.items():
        for code in reactors:
            db.execute(
                "INSERT OR IGNORE INTO recipe_reactors(recipe_id, reactor_id) VALUES (?, ?)",
                (recipe_ids[recipe_code], reactor_ids[code]),
            )
    steps = [
        ("H2O", 95.0, 600),
        ("H2SO4", 50.0, 900),
        ("LIQUID_2_1", 30.0, 600),
        ("SMS_9", 20.0, 480),
        ("LEMON_YG", 10.0, 300),
        ("AL_OH_3", 10.0, 480),
    ]
    cumulative = 0.0
    for index, (material, weight, duration) in enumerate(steps, start=1):
        cumulative += weight
        db.execute(
            """
            INSERT INTO recipe_steps(
                recipe_id, step_no, material_id, target_weight_kg,
                tolerance_kg, target_duration_sec, cumulative_target_kg
            ) VALUES (?, ?, ?, ?, 1.0, ?, ?)
            """,
            (recipe_ids["RECIPE_2"], index, material_ids[material], weight, duration, cumulative),
        )


def _seed_runtime_config(db: Database, now: str) -> None:
    recipe_id = db.query("SELECT id FROM recipes WHERE code='RECIPE_2'")[0]["id"]
    for index, row in enumerate(db.query("SELECT id FROM reactors ORDER BY id")):
        db.execute(
            """
            INSERT OR IGNORE INTO reactor_runtime_config(
                reactor_id, active_recipe_id, base_weight_kg, updated_at
            ) VALUES (?, ?, ?, ?)
            """,
            (row["id"], recipe_id, 820.0 + index * 12, now),
        )


def _seed_demo_history(db: Database) -> None:
    if db.query("SELECT id FROM sensor_minute_records LIMIT 1"):
        return
    reactors = db.query("SELECT id, code, sort_order FROM reactors ORDER BY id")
    now = datetime.now().replace(second=0, microsecond=0)
    for minute_index in range(180, -1, -1):
        stamp = now - timedelta(minutes=minute_index)
        for reactor_index, reactor in enumerate(reactors):
            phase = (180 - minute_index) / 11 + reactor_index * 0.7
            weight = 980 + reactor_index * 24 + math.sin(phase) * 55 + math.sin(phase * 0.31) * 22
            temperature = 86 + reactor_index * 1.5 + math.sin(phase * 0.45) * 7
            state = "feeding" if math.sin(phase * 0.72) > 0.35 else "stable"
            db.execute(
                """
                INSERT OR IGNORE INTO sensor_minute_records(
                    reactor_id, recorded_minute, weight_last, weight_min, weight_max,
                    weight_avg, temperature_last, temperature_min, temperature_max,
                    temperature_avg, sample_count, good_sample_count,
                    communication_ratio, inferred_state, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 60, 60, 1.0, ?, ?)
                """,
                (
                    reactor["id"],
                    stamp.strftime("%Y-%m-%d %H:%M:00"),
                    round(weight, 2),
                    round(weight - 2.5, 2),
                    round(weight + 2.8, 2),
                    round(weight, 2),
                    round(temperature, 2),
                    round(temperature - 0.8, 2),
                    round(temperature + 0.9, 2),
                    round(temperature, 2),
                    state,
                    now.isoformat(timespec="seconds"),
                ),
            )
