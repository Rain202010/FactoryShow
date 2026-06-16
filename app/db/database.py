"""SQLite persistence for configuration, minute history and state events."""

from __future__ import annotations

import json
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Any, Iterable

from app.models import ManualRecord, MinuteRecord


class Database:
    def __init__(self, path: Path):
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._conn = sqlite3.connect(self.path)
        self._conn.row_factory = sqlite3.Row
        self._conn.execute("PRAGMA foreign_keys = ON")
        self._conn.execute("PRAGMA journal_mode = WAL")
        self._conn.execute("PRAGMA synchronous = NORMAL")
        self._conn.execute("PRAGMA busy_timeout = 5000")
        self.create_schema()

    def create_schema(self) -> None:
        self._conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS reactor_groups (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                code TEXT NOT NULL UNIQUE,
                display_name TEXT NOT NULL,
                sort_order INTEGER NOT NULL DEFAULT 0,
                enabled INTEGER NOT NULL DEFAULT 1
            );

            CREATE TABLE IF NOT EXISTS reactors (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                code TEXT NOT NULL UNIQUE,
                display_name TEXT NOT NULL,
                group_id INTEGER NOT NULL,
                sort_order INTEGER NOT NULL DEFAULT 0,
                has_weight INTEGER NOT NULL DEFAULT 1,
                has_temperature INTEGER NOT NULL DEFAULT 1,
                enabled INTEGER NOT NULL DEFAULT 1,
                note TEXT,
                FOREIGN KEY (group_id) REFERENCES reactor_groups(id)
            );

            CREATE TABLE IF NOT EXISTS materials_v2 (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                code TEXT NOT NULL UNIQUE,
                display_name TEXT NOT NULL,
                chinese_name TEXT,
                chemical_formula TEXT,
                color_hex TEXT NOT NULL DEFAULT '#2F6BFF',
                sort_order INTEGER NOT NULL DEFAULT 0,
                enabled INTEGER NOT NULL DEFAULT 1,
                note TEXT
            );

            CREATE TABLE IF NOT EXISTS material_tanks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                code TEXT NOT NULL UNIQUE,
                display_name TEXT NOT NULL,
                material_id INTEGER NOT NULL,
                monitor_group_code TEXT NOT NULL,
                source_type TEXT NOT NULL DEFAULT 'tank',
                source_label TEXT,
                ui_color_hex TEXT,
                sort_order INTEGER NOT NULL DEFAULT 0,
                enabled INTEGER NOT NULL DEFAULT 1,
                FOREIGN KEY (material_id) REFERENCES materials_v2(id)
            );

            CREATE TABLE IF NOT EXISTS recipes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                code TEXT NOT NULL UNIQUE,
                name TEXT NOT NULL,
                version INTEGER NOT NULL DEFAULT 1,
                target_temp_min REAL,
                target_temp_max REAL,
                enabled INTEGER NOT NULL DEFAULT 1,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL,
                note TEXT
            );

            CREATE TABLE IF NOT EXISTS recipe_reactors (
                recipe_id INTEGER NOT NULL,
                reactor_id INTEGER NOT NULL,
                is_default INTEGER NOT NULL DEFAULT 0,
                PRIMARY KEY (recipe_id, reactor_id),
                FOREIGN KEY (recipe_id) REFERENCES recipes(id) ON DELETE CASCADE,
                FOREIGN KEY (reactor_id) REFERENCES reactors(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS recipe_steps (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                recipe_id INTEGER NOT NULL,
                step_no INTEGER NOT NULL,
                material_id INTEGER NOT NULL,
                target_weight_kg REAL NOT NULL,
                tolerance_kg REAL NOT NULL DEFAULT 1.0,
                target_duration_sec INTEGER NOT NULL,
                cumulative_target_kg REAL,
                enabled INTEGER NOT NULL DEFAULT 1,
                note TEXT,
                UNIQUE (recipe_id, step_no),
                FOREIGN KEY (recipe_id) REFERENCES recipes(id) ON DELETE CASCADE,
                FOREIGN KEY (material_id) REFERENCES materials_v2(id)
            );

            CREATE TABLE IF NOT EXISTS reactor_runtime_config (
                reactor_id INTEGER PRIMARY KEY,
                active_recipe_id INTEGER,
                base_weight_kg REAL NOT NULL DEFAULT 0,
                feed_start_delta_kg REAL NOT NULL DEFAULT 0.8,
                feed_stop_delta_kg REAL NOT NULL DEFAULT 0.2,
                feed_start_hold_sec INTEGER NOT NULL DEFAULT 3,
                feed_stop_hold_sec INTEGER NOT NULL DEFAULT 5,
                transfer_threshold_kg REAL NOT NULL DEFAULT 0.8,
                transfer_tolerance_kg REAL NOT NULL DEFAULT 5.0,
                updated_at TEXT NOT NULL,
                FOREIGN KEY (reactor_id) REFERENCES reactors(id) ON DELETE CASCADE,
                FOREIGN KEY (active_recipe_id) REFERENCES recipes(id)
            );

            CREATE TABLE IF NOT EXISTS sensor_minute_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                reactor_id INTEGER NOT NULL,
                recorded_minute TEXT NOT NULL,
                weight_last REAL,
                weight_min REAL,
                weight_max REAL,
                weight_avg REAL,
                temperature_last REAL,
                temperature_min REAL,
                temperature_max REAL,
                temperature_avg REAL,
                sample_count INTEGER NOT NULL DEFAULT 0,
                good_sample_count INTEGER NOT NULL DEFAULT 0,
                communication_ratio REAL NOT NULL DEFAULT 0,
                inferred_state TEXT NOT NULL DEFAULT 'unknown',
                inferred_material_id INTEGER,
                created_at TEXT NOT NULL,
                UNIQUE (reactor_id, recorded_minute),
                FOREIGN KEY (reactor_id) REFERENCES reactors(id),
                FOREIGN KEY (inferred_material_id) REFERENCES materials_v2(id)
            );

            CREATE TABLE IF NOT EXISTS state_events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                reactor_id INTEGER NOT NULL,
                event_type TEXT NOT NULL,
                state TEXT NOT NULL,
                source TEXT NOT NULL,
                material_id INTEGER,
                started_at TEXT NOT NULL,
                ended_at TEXT,
                start_weight_kg REAL,
                end_weight_kg REAL,
                details_json TEXT,
                FOREIGN KEY (reactor_id) REFERENCES reactors(id),
                FOREIGN KEY (material_id) REFERENCES materials_v2(id)
            );

            CREATE TABLE IF NOT EXISTS realtime_last_values (
                reactor_id INTEGER PRIMARY KEY,
                sampled_at TEXT NOT NULL,
                weight_kg REAL,
                temperature_c REAL,
                communication_ok INTEGER NOT NULL DEFAULT 0,
                weight_quality TEXT NOT NULL DEFAULT 'unknown',
                temperature_quality TEXT NOT NULL DEFAULT 'unknown',
                FOREIGN KEY (reactor_id) REFERENCES reactors(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS system_settings_v2 (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL,
                value_type TEXT NOT NULL DEFAULT 'string',
                description TEXT,
                updated_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS operation_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                operated_at TEXT NOT NULL,
                operation_type TEXT NOT NULL,
                target_type TEXT,
                target_id TEXT,
                summary TEXT NOT NULL,
                details_json TEXT
            );

            CREATE TABLE IF NOT EXISTS manual_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                recorded_at TEXT NOT NULL,
                display_group TEXT NOT NULL,
                kettle_code TEXT NOT NULL,
                weight REAL NOT NULL,
                temperature REAL NOT NULL,
                material_code TEXT,
                status TEXT NOT NULL,
                note TEXT
            );

            CREATE INDEX IF NOT EXISTS idx_minute_reactor_time
                ON sensor_minute_records(reactor_id, recorded_minute);
            CREATE INDEX IF NOT EXISTS idx_state_event_reactor_time
                ON state_events(reactor_id, started_at);
            CREATE INDEX IF NOT EXISTS idx_recipe_step_recipe_no
                ON recipe_steps(recipe_id, step_no);
            """
        )
        self._conn.commit()

    def execute_many(self, sql: str, rows: Iterable[tuple]) -> None:
        self._conn.executemany(sql, rows)
        self._conn.commit()

    def execute(self, sql: str, params: tuple = ()) -> sqlite3.Cursor:
        cursor = self._conn.execute(sql, params)
        self._conn.commit()
        return cursor

    def query(self, sql: str, params: tuple = ()) -> list[sqlite3.Row]:
        return self._conn.execute(sql, params).fetchall()

    def upsert_setting(self, key: str, value: str, description: str = "") -> None:
        now = datetime.now().isoformat(timespec="seconds")
        self._conn.execute(
            """
            INSERT INTO system_settings_v2(key, value, value_type, description, updated_at)
            VALUES (?, ?, 'string', ?, ?)
            ON CONFLICT(key) DO UPDATE SET
                value = excluded.value,
                description = excluded.description,
                updated_at = excluded.updated_at
            """,
            (key, value, description, now),
        )
        self._conn.commit()

    def get_setting(self, key: str, default: str = "") -> str:
        row = self._conn.execute(
            "SELECT value FROM system_settings_v2 WHERE key = ?", (key,)
        ).fetchone()
        return row["value"] if row else default

    def reactor_id(self, code: str) -> int | None:
        row = self._conn.execute("SELECT id FROM reactors WHERE code = ?", (code,)).fetchone()
        return int(row["id"]) if row else None

    def material_id(self, code: str | None) -> int | None:
        if not code:
            return None
        row = self._conn.execute(
            "SELECT id FROM materials_v2 WHERE code = ?", (code,)
        ).fetchone()
        return int(row["id"]) if row else None

    def upsert_minute_record(self, record: MinuteRecord) -> None:
        reactor_id = self.reactor_id(record.reactor_code)
        if reactor_id is None:
            return
        material_id = self.material_id(record.inferred_material_code)
        self._conn.execute(
            """
            INSERT INTO sensor_minute_records(
                reactor_id, recorded_minute, weight_last, weight_min, weight_max, weight_avg,
                temperature_last, temperature_min, temperature_max, temperature_avg,
                sample_count, good_sample_count, communication_ratio, inferred_state,
                inferred_material_id, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(reactor_id, recorded_minute) DO UPDATE SET
                weight_last=excluded.weight_last,
                weight_min=excluded.weight_min,
                weight_max=excluded.weight_max,
                weight_avg=excluded.weight_avg,
                temperature_last=excluded.temperature_last,
                temperature_min=excluded.temperature_min,
                temperature_max=excluded.temperature_max,
                temperature_avg=excluded.temperature_avg,
                sample_count=excluded.sample_count,
                good_sample_count=excluded.good_sample_count,
                communication_ratio=excluded.communication_ratio,
                inferred_state=excluded.inferred_state,
                inferred_material_id=excluded.inferred_material_id
            """,
            (
                reactor_id,
                record.recorded_minute.strftime("%Y-%m-%d %H:%M:00"),
                record.weight_last,
                record.weight_min,
                record.weight_max,
                record.weight_avg,
                record.temperature_last,
                record.temperature_min,
                record.temperature_max,
                record.temperature_avg,
                record.sample_count,
                record.good_sample_count,
                record.communication_ratio,
                record.inferred_state,
                material_id,
                datetime.now().isoformat(timespec="seconds"),
            ),
        )
        self._conn.commit()

    def update_last_value(
        self,
        reactor_code: str,
        sampled_at: datetime,
        weight: float | None,
        temperature: float | None,
        communication_ok: bool,
        quality: str,
    ) -> None:
        reactor_id = self.reactor_id(reactor_code)
        if reactor_id is None:
            return
        self._conn.execute(
            """
            INSERT INTO realtime_last_values(
                reactor_id, sampled_at, weight_kg, temperature_c,
                communication_ok, weight_quality, temperature_quality
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(reactor_id) DO UPDATE SET
                sampled_at=excluded.sampled_at,
                weight_kg=excluded.weight_kg,
                temperature_c=excluded.temperature_c,
                communication_ok=excluded.communication_ok,
                weight_quality=excluded.weight_quality,
                temperature_quality=excluded.temperature_quality
            """,
            (
                reactor_id,
                sampled_at.isoformat(timespec="seconds"),
                weight,
                temperature,
                int(communication_ok),
                quality,
                quality,
            ),
        )
        self._conn.commit()

    def list_reactors(self) -> list[dict[str, Any]]:
        rows = self.query(
            """
            SELECT r.code, r.display_name, g.code AS group_code, g.display_name AS group_name,
                   r.sort_order, r.has_temperature
            FROM reactors r
            JOIN reactor_groups g ON g.id = r.group_id
            WHERE r.enabled = 1
            ORDER BY g.sort_order, r.sort_order
            """
        )
        return [dict(row) for row in rows]

    def list_materials(self) -> list[dict[str, Any]]:
        return [
            dict(row)
            for row in self.query(
                """
                SELECT code, display_name, chinese_name, chemical_formula, color_hex
                FROM materials_v2 WHERE enabled = 1 ORDER BY sort_order
                """
            )
        ]

    def list_recipes(self) -> list[dict[str, Any]]:
        return [
            dict(row)
            for row in self.query(
                "SELECT id, code, name, target_temp_min, target_temp_max "
                "FROM recipes WHERE enabled = 1 ORDER BY id"
            )
        ]

    def recipe_detail(self, recipe_id: int) -> dict[str, Any]:
        recipe = self._conn.execute(
            "SELECT * FROM recipes WHERE id = ?", (recipe_id,)
        ).fetchone()
        if not recipe:
            return {}
        reactor_rows = self.query(
            """
            SELECT r.code FROM recipe_reactors rr
            JOIN reactors r ON r.id = rr.reactor_id
            WHERE rr.recipe_id = ? ORDER BY r.sort_order
            """,
            (recipe_id,),
        )
        steps = self.query(
            """
            SELECT rs.id, rs.step_no, m.code AS material_code, m.display_name AS material_name,
                   rs.target_weight_kg, rs.tolerance_kg, rs.target_duration_sec,
                   rs.cumulative_target_kg
            FROM recipe_steps rs
            JOIN materials_v2 m ON m.id = rs.material_id
            WHERE rs.recipe_id = ? AND rs.enabled = 1
            ORDER BY rs.step_no
            """,
            (recipe_id,),
        )
        result = dict(recipe)
        result["reactors"] = [row["code"] for row in reactor_rows]
        result["steps"] = [dict(row) for row in steps]
        return result

    def save_recipe(self, payload: dict[str, Any]) -> int:
        now = datetime.now().isoformat(timespec="seconds")
        recipe_id = int(payload.get("id") or 0)
        try:
            self._conn.execute("BEGIN")
            if recipe_id:
                self._conn.execute(
                    """
                    UPDATE recipes SET name=?, target_temp_min=?, target_temp_max=?,
                        version=version+1, updated_at=? WHERE id=?
                    """,
                    (
                        payload["name"],
                        payload.get("target_temp_min"),
                        payload.get("target_temp_max"),
                        now,
                        recipe_id,
                    ),
                )
            else:
                code = payload.get("code") or f"RECIPE_{int(datetime.now().timestamp())}"
                cursor = self._conn.execute(
                    """
                    INSERT INTO recipes(
                        code, name, version, target_temp_min, target_temp_max,
                        enabled, created_at, updated_at
                    ) VALUES (?, ?, 1, ?, ?, 1, ?, ?)
                    """,
                    (
                        code,
                        payload["name"],
                        payload.get("target_temp_min"),
                        payload.get("target_temp_max"),
                        now,
                        now,
                    ),
                )
                recipe_id = int(cursor.lastrowid)

            self._conn.execute("DELETE FROM recipe_reactors WHERE recipe_id = ?", (recipe_id,))
            for code in payload.get("reactors", []):
                reactor_id = self.reactor_id(code)
                if reactor_id:
                    self._conn.execute(
                        "INSERT INTO recipe_reactors(recipe_id, reactor_id) VALUES (?, ?)",
                        (recipe_id, reactor_id),
                    )

            self._conn.execute("DELETE FROM recipe_steps WHERE recipe_id = ?", (recipe_id,))
            cumulative = 0.0
            for index, step in enumerate(payload.get("steps", []), start=1):
                material_id = self.material_id(step["material_code"])
                if material_id is None:
                    raise ValueError(f"Unknown material: {step['material_code']}")
                target = float(step["target_weight_kg"])
                cumulative += target
                self._conn.execute(
                    """
                    INSERT INTO recipe_steps(
                        recipe_id, step_no, material_id, target_weight_kg,
                        tolerance_kg, target_duration_sec, cumulative_target_kg
                    ) VALUES (?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        recipe_id,
                        index,
                        material_id,
                        target,
                        float(step.get("tolerance_kg", 1.0)),
                        int(step["target_duration_sec"]),
                        cumulative,
                    ),
                )
            self._conn.execute(
                """
                INSERT INTO operation_logs(
                    operated_at, operation_type, target_type, target_id, summary, details_json
                ) VALUES (?, 'save', 'recipe', ?, ?, ?)
                """,
                (now, str(recipe_id), f"保存配方 {payload['name']}", json.dumps(payload, ensure_ascii=False)),
            )
            self._conn.commit()
            return recipe_id
        except Exception:
            self._conn.rollback()
            raise

    def query_minute_records(
        self, reactor_code: str, start_at: str, end_at: str
    ) -> list[dict[str, Any]]:
        rows = self.query(
            """
            SELECT smr.recorded_minute, smr.weight_last, smr.weight_min, smr.weight_max,
                   smr.weight_avg, smr.temperature_last, smr.temperature_min,
                   smr.temperature_max, smr.temperature_avg, smr.inferred_state,
                   m.display_name AS material_name
            FROM sensor_minute_records smr
            JOIN reactors r ON r.id = smr.reactor_id
            LEFT JOIN materials_v2 m ON m.id = smr.inferred_material_id
            WHERE r.code = ? AND smr.recorded_minute BETWEEN ? AND ?
            ORDER BY smr.recorded_minute
            """,
            (reactor_code, start_at, end_at),
        )
        return [dict(row) for row in rows]

    def query_state_events(
        self, reactor_code: str, event_type: str, start_at: str, end_at: str
    ) -> list[dict[str, Any]]:
        rows = self.query(
            """
            SELECT se.started_at, se.ended_at, se.state, se.source
            FROM state_events se
            JOIN reactors r ON r.id = se.reactor_id
            WHERE r.code = ? AND se.event_type = ?
              AND se.started_at <= ?
              AND COALESCE(se.ended_at, ?) >= ?
            ORDER BY se.started_at
            """,
            (reactor_code, event_type, end_at, end_at, start_at),
        )
        return [dict(row) for row in rows]

    def add_state_event(
        self,
        reactor_code: str,
        event_type: str,
        state: str,
        source: str,
        started_at: datetime,
        weight: float | None,
        material_code: str | None = None,
    ) -> int | None:
        reactor_id = self.reactor_id(reactor_code)
        if reactor_id is None:
            return None
        cursor = self._conn.execute(
            """
            INSERT INTO state_events(
                reactor_id, event_type, state, source, material_id,
                started_at, start_weight_kg
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                reactor_id,
                event_type,
                state,
                source,
                self.material_id(material_code),
                started_at.isoformat(timespec="seconds"),
                weight,
            ),
        )
        self._conn.commit()
        return int(cursor.lastrowid)

    def close_state_event(self, event_id: int, ended_at: datetime, end_weight: float) -> None:
        self._conn.execute(
            "UPDATE state_events SET ended_at=?, end_weight_kg=? WHERE id=?",
            (ended_at.isoformat(timespec="seconds"), end_weight, event_id),
        )
        self._conn.commit()

    def add_manual_record(self, record: ManualRecord) -> None:
        self._conn.execute(
            """
            INSERT INTO manual_records(
                recorded_at, display_group, kettle_code, weight,
                temperature, material_code, status
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                record.recorded_at.isoformat(timespec="seconds"),
                record.display_group,
                record.kettle_code,
                record.weight,
                record.temperature,
                record.material_code,
                record.status,
            ),
        )
        self._conn.commit()

    def list_manual_records(self) -> list[sqlite3.Row]:
        return self.query(
            """
            SELECT recorded_at, display_group, kettle_code, weight,
                   temperature, material_code, status
            FROM manual_records ORDER BY recorded_at DESC, id DESC LIMIT 500
            """
        )

    def close(self) -> None:
        self._conn.close()
