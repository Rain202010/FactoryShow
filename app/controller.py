"""Qt-facing application controller for the QML user interface."""

from __future__ import annotations

from collections import defaultdict, deque
from datetime import datetime, timedelta
import json
from statistics import mean
from typing import Any

from PySide6.QtCore import Property, QObject, QTimer, Signal, Slot

from app.acquisition.base import AcquisitionSource
from app.config import DATA_DIR
from app.db.database import Database
from app.engine.state_engine import StateEngine
from app.models import KettleSample, MinuteRecord


class AppController(QObject):
    reactorsChanged = Signal()
    clockChanged = Signal()
    healthChanged = Signal()
    trendChanged = Signal()
    recipesChanged = Signal()
    recipeDetailChanged = Signal()
    notificationChanged = Signal()
    layoutChanged = Signal()

    DEFAULT_INLET_ANCHORS = [
        {"x": 0.115, "y": 0.012},
        {"x": 0.245, "y": 0.002},
        {"x": 0.375, "y": 0.012},
        {"x": 0.505, "y": 0.002},
        {"x": 0.635, "y": 0.012},
        {"x": 0.755, "y": 0.002},
        {"x": 0.875, "y": 0.012},
    ]

    def __init__(self, db: Database, source: AcquisitionSource):
        super().__init__()
        self.db = db
        self.source = source
        self.engine = StateEngine(start_hold=1)
        self._clock = ""
        self._reactors: list[dict[str, Any]] = []
        self._reactor_defs = db.list_reactors()
        self._materials = db.list_materials()
        self._recipes = db.list_recipes()
        self._recipe_detail: dict[str, Any] = {}
        self._trend_data: list[dict[str, Any]] = []
        self._notification = ""
        self._last_record = "--"
        self._database_status = "正常"
        self._communication_status = "正常"
        self._buffers: dict[str, list[KettleSample]] = defaultdict(list)
        self._live_history: dict[str, deque[dict[str, Any]]] = defaultdict(
            lambda: deque(maxlen=240)
        )
        self._open_mixing_events: dict[str, int] = {}
        self._last_mixing: dict[str, bool] = {}
        self._current_minute = datetime.now().replace(second=0, microsecond=0)
        self._layout_path = DATA_DIR / "diagram_layout.json"
        self._inlet_anchors = self._load_inlet_anchors()

        self.sample_timer = QTimer(self)
        self.sample_timer.timeout.connect(self.refresh_samples)
        self.sample_timer.start(1000)
        self.clock_timer = QTimer(self)
        self.clock_timer.timeout.connect(self.update_clock)
        self.clock_timer.start(1000)
        self.notification_timer = QTimer(self)
        self.notification_timer.setSingleShot(True)
        self.notification_timer.timeout.connect(self.clear_notification)
        self.update_clock()
        self.refresh_samples()

    @Property("QVariantList", notify=reactorsChanged)
    def reactors(self) -> list[dict[str, Any]]:
        return self._reactors

    @Property("QVariantList", constant=True)
    def reactorDefinitions(self) -> list[dict[str, Any]]:
        return self._reactor_defs

    @Property("QVariantList", constant=True)
    def materials(self) -> list[dict[str, Any]]:
        return self._materials

    @Property("QVariantList", notify=recipesChanged)
    def recipes(self) -> list[dict[str, Any]]:
        return self._recipes

    @Property("QVariantMap", notify=recipeDetailChanged)
    def recipeDetail(self) -> dict[str, Any]:
        return self._recipe_detail

    @Property("QVariantList", notify=trendChanged)
    def trendData(self) -> list[dict[str, Any]]:
        return self._trend_data

    @Property(str, notify=clockChanged)
    def clock(self) -> str:
        return self._clock

    @Property(str, notify=healthChanged)
    def communicationStatus(self) -> str:
        return self._communication_status

    @Property(str, notify=healthChanged)
    def databaseStatus(self) -> str:
        return self._database_status

    @Property(str, notify=healthChanged)
    def lastRecord(self) -> str:
        return self._last_record

    @Property(str, notify=notificationChanged)
    def notification(self) -> str:
        return self._notification

    @Property("QVariantList", notify=layoutChanged)
    def inletAnchors(self) -> list[dict[str, float]]:
        return [dict(anchor) for anchor in self._inlet_anchors]

    def _load_inlet_anchors(self) -> list[dict[str, float]]:
        try:
            payload = json.loads(self._layout_path.read_text(encoding="utf-8"))
            anchors = payload.get("reactor_inlet_anchors", [])
            if len(anchors) != 7:
                raise ValueError("入口锚点数量必须为 7")
            return [
                {
                    "x": max(0.0, min(1.0, float(anchor["x"]))),
                    "y": max(0.0, min(1.0, float(anchor["y"]))),
                }
                for anchor in anchors
            ]
        except (OSError, ValueError, TypeError, KeyError, json.JSONDecodeError):
            return [dict(anchor) for anchor in self.DEFAULT_INLET_ANCHORS]

    @Slot(int, float, float)
    def updateInletAnchor(self, index: int, x: float, y: float) -> None:
        if not 0 <= index < len(self._inlet_anchors):
            return
        self._inlet_anchors[index] = {
            "x": max(0.0, min(1.0, x)),
            "y": max(0.0, min(1.0, y)),
        }
        self.layoutChanged.emit()

    @Slot()
    def saveDiagramLayout(self) -> None:
        try:
            DATA_DIR.mkdir(parents=True, exist_ok=True)
            payload = {"reactor_inlet_anchors": self._inlet_anchors}
            self._layout_path.write_text(
                json.dumps(payload, ensure_ascii=False, indent=2),
                encoding="utf-8",
            )
            self._notify("管线入口坐标已保存")
        except OSError as exc:
            self._notify(f"坐标保存失败：{exc}")

    @Slot()
    def resetDiagramLayout(self) -> None:
        self._inlet_anchors = [
            dict(anchor) for anchor in self.DEFAULT_INLET_ANCHORS
        ]
        self.layoutChanged.emit()
        self.saveDiagramLayout()

    @Slot()
    def update_clock(self) -> None:
        self._clock = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.clockChanged.emit()

    @Slot()
    def refresh_samples(self) -> None:
        try:
            samples = self.engine.enrich(self.source.read_samples())
            self._reactors = [self._sample_to_map(samples[definition["code"]]) for definition in self._reactor_defs]
            self._communication_status = (
                "正常" if all(sample.comm_ok for sample in samples.values()) else "部分异常"
            )
            for sample in samples.values():
                self._buffers[sample.kettle_code].append(sample)
                self._live_history[sample.kettle_code].append(
                    {
                        "time": sample.sampled_at.strftime("%H:%M:%S"),
                        "timestamp": sample.sampled_at.timestamp(),
                        "weight": sample.weight,
                        "temperature": sample.temperature or 0,
                        "mixing": 1 if sample.mixing else 0,
                    }
                )
                self._track_mixing_event(sample)
            self._flush_previous_minute_if_needed()
            self.reactorsChanged.emit()
            self.healthChanged.emit()
        except Exception as exc:
            self._communication_status = "异常"
            self._notify(f"采集失败：{exc}")
            self.healthChanged.emit()

    def _sample_to_map(self, sample: KettleSample) -> dict[str, Any]:
        minutes, seconds = divmod(sample.feed_elapsed_sec, 60)
        return {
            "code": sample.kettle_code,
            "group": sample.display_group,
            "weight": sample.weight,
            "temperature": sample.temperature if sample.temperature is not None else 0.0,
            "materialCode": sample.material_code,
            "status": sample.status,
            "mixing": sample.mixing,
            "commOk": sample.comm_ok,
            "quality": sample.quality,
            "feedTime": f"{minutes:02d}:{seconds:02d}",
        }

    def _flush_previous_minute_if_needed(self) -> None:
        minute = datetime.now().replace(second=0, microsecond=0)
        if minute == self._current_minute:
            return
        try:
            for code, samples in self._buffers.items():
                if not samples:
                    continue
                good = [sample for sample in samples if sample.comm_ok and sample.quality == "good"]
                weights = [sample.weight for sample in good]
                temperatures = [
                    sample.temperature for sample in good if sample.temperature is not None
                ]
                last = samples[-1]
                self.db.upsert_minute_record(
                    MinuteRecord(
                        reactor_code=code,
                        recorded_minute=self._current_minute,
                        weight_last=last.weight if last.comm_ok else None,
                        weight_min=min(weights) if weights else None,
                        weight_max=max(weights) if weights else None,
                        weight_avg=mean(weights) if weights else None,
                        temperature_last=last.temperature if last.comm_ok else None,
                        temperature_min=min(temperatures) if temperatures else None,
                        temperature_max=max(temperatures) if temperatures else None,
                        temperature_avg=mean(temperatures) if temperatures else None,
                        sample_count=len(samples),
                        good_sample_count=len(good),
                        communication_ratio=len(good) / len(samples),
                        inferred_state=last.status,
                        inferred_material_code=last.material_code,
                    )
                )
                self.db.update_last_value(
                    code,
                    last.sampled_at,
                    last.weight,
                    last.temperature,
                    last.comm_ok,
                    last.quality,
                )
            self._buffers.clear()
            self._current_minute = minute
            self._last_record = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self._database_status = "正常"
            self.healthChanged.emit()
        except Exception as exc:
            self._database_status = "异常"
            self._notify(f"历史记录写入失败：{exc}")
            self.healthChanged.emit()

    def _track_mixing_event(self, sample: KettleSample) -> None:
        previous = self._last_mixing.get(sample.kettle_code)
        if previous is None:
            self._last_mixing[sample.kettle_code] = sample.mixing
            if sample.mixing:
                event_id = self.db.add_state_event(
                    sample.kettle_code,
                    "mixing",
                    "running",
                    "inferred_weight",
                    sample.sampled_at,
                    sample.weight,
                    sample.material_code,
                )
                if event_id:
                    self._open_mixing_events[sample.kettle_code] = event_id
            return
        if previous == sample.mixing:
            return
        if sample.mixing:
            event_id = self.db.add_state_event(
                sample.kettle_code,
                "mixing",
                "running",
                "inferred_weight",
                sample.sampled_at,
                sample.weight,
                sample.material_code,
            )
            if event_id:
                self._open_mixing_events[sample.kettle_code] = event_id
        else:
            event_id = self._open_mixing_events.pop(sample.kettle_code, None)
            if event_id:
                self.db.close_state_event(event_id, sample.sampled_at, sample.weight)
        self._last_mixing[sample.kettle_code] = sample.mixing

    @Slot(str, int)
    def queryTrend(self, reactor_code: str, hours: int) -> None:
        end = datetime.now()
        start = end - timedelta(hours=max(hours, 1))
        rows = self.db.query_minute_records(
            reactor_code,
            start.strftime("%Y-%m-%d %H:%M:%S"),
            end.strftime("%Y-%m-%d %H:%M:%S"),
        )
        self._trend_data = [
            {
                "time": row["recorded_minute"][11:16],
                "weight": row["weight_avg"] or 0,
                "temperature": row["temperature_avg"] or 0,
                "mixing": 1 if row["inferred_state"] in {"feeding", "discharging"} else 0,
            }
            for row in rows
        ]
        self.trendChanged.emit()

    @Slot(str, int, str, result="QVariantMap")
    def queryRecords(self, reactor_code: str, hours: int, record_type: str) -> dict[str, Any]:
        end = datetime.now()
        start = end - timedelta(hours=max(hours, 1))
        start_text = start.strftime("%Y-%m-%d %H:%M:%S")
        end_text = end.strftime("%Y-%m-%d %H:%M:%S")
        if record_type == "mixing":
            events = self.db.query_state_events(
                reactor_code, "mixing", start_text, end_text
            )
            rows = []
            for index, event in enumerate(events, start=1):
                rows.append(
                    {
                        "index": index,
                        "time": event["started_at"],
                        "value": "运行" if event["state"] == "running" else "停止",
                        "status": event["source"],
                    }
                )
            return {"rows": rows, "maximum": "-", "minimum": "-", "average": "-"}

        source_rows = self.db.query_minute_records(
            reactor_code, start_text, end_text
        )
        field = "weight_last" if record_type == "weight" else "temperature_last"
        values = [float(row[field]) for row in source_rows if row[field] is not None]
        rows = [
            {
                "index": index,
                "time": row["recorded_minute"],
                "value": round(float(row[field]), 2) if row[field] is not None else "-",
                "status": "正常" if row[field] is not None else "异常",
            }
            for index, row in enumerate(reversed(source_rows), start=1)
        ]
        return {
            "rows": rows,
            "maximum": round(max(values), 2) if values else "-",
            "minimum": round(min(values), 2) if values else "-",
            "average": round(mean(values), 2) if values else "-",
        }

    @Slot(int)
    def loadRecipe(self, recipe_id: int) -> None:
        self._recipe_detail = self.db.recipe_detail(recipe_id)
        self.recipeDetailChanged.emit()

    @Slot("QVariantMap", result=bool)
    def saveRecipe(self, payload: dict[str, Any]) -> bool:
        try:
            if not str(payload.get("name", "")).strip():
                raise ValueError("配方名称不能为空")
            if not payload.get("reactors"):
                raise ValueError("至少选择一台适用反应釜")
            steps = payload.get("steps", [])
            if not steps:
                raise ValueError("至少需要一个加料步骤")
            self.db.save_recipe(dict(payload))
            self._recipes = self.db.list_recipes()
            self.recipesChanged.emit()
            self._notify("配方保存成功")
            return True
        except Exception as exc:
            self._notify(f"配方保存失败：{exc}")
            return False

    @Slot(str, result="QVariantList")
    def reactorsForGroup(self, group_code: str) -> list[dict[str, Any]]:
        return [row for row in self._reactors if row["group"] == group_code]

    @Slot(str, result="QVariantMap")
    def reactorByCode(self, code: str) -> dict[str, Any]:
        for reactor in self._reactors:
            if reactor["code"] == code:
                return reactor
        return {}

    @Slot(str, result="QVariantList")
    def liveHistory(self, code: str) -> list[dict[str, Any]]:
        return list(self._live_history[code])

    def _notify(self, text: str) -> None:
        self._notification = text
        self.notificationChanged.emit()
        self.notification_timer.start(4500)

    @Slot()
    def clear_notification(self) -> None:
        self._notification = ""
        self.notificationChanged.emit()
