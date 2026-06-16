"""主窗口。

包含顶部导航栏、分组切换、页面路由和定时采样刷新逻辑。
是整个应用 UI 的顶层容器。
"""

from __future__ import annotations

from PySide6.QtCore import QDateTime, QTimer, Qt
from PySide6.QtWidgets import (
    QButtonGroup,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from app.acquisition.base import AcquisitionSource
from app.config import APP_NAME
from app.db.database import Database
from app.engine.state_engine import StateEngine
from app.models import ManualRecord
from app.ui.overview import OverviewPage
from app.ui.records_page import RecordsPage
from app.ui.simple_pages import SimplePage
from app.ui.styles import APP_STYLE

# 支持的分组列表
GROUPS = ("1/2 号五种料", "3 号七种料", "4/5/6 组三层")


class MainWindow(QMainWindow):
    """应用主窗口，负责整体布局和页面调度。

    通过 QTimer 定时驱动数据采集 -> 状态引擎 -> UI 刷新的流水线。
    """

    def __init__(self, db: Database, source: AcquisitionSource):
        super().__init__()
        self.db = db
        self.source = source
        self.engine = StateEngine()
        self.samples = {}

        # 窗口基础配置
        self.setWindowTitle(APP_NAME)
        self.resize(1440, 900)
        self.setStyleSheet(APP_STYLE)

        # 创建所有子页面
        self.overview = OverviewPage()
        self.records = RecordsPage(db)
        self.trends = SimplePage("趋势", "第一版显示实时模拟数据。历史曲线可在硬件接入和正式记录规则确认后完善。")
        self.recipe = SimplePage("配方/物料", "第一版用于维护显示和模拟步骤。完整批次配方管理后期实现。")
        self.settings = SimplePage(
            "设置",
            "当前使用模拟采集源。硬件接入方式已预留 Modbus RTU/TCP：配置串口或 IP、站号、寄存器地址和缩放系数后替换采集源。",
        )

        # 使用 QStackedWidget 实现页面切换
        self.stack = QStackedWidget()
        self.stack.addWidget(self.overview)
        self.stack.addWidget(self.records)
        self.stack.addWidget(self.trends)
        self.stack.addWidget(self.recipe)
        self.stack.addWidget(self.settings)

        # 根布局：顶部导航栏 + 页面栈
        root = QWidget()
        root_layout = QVBoxLayout(root)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)
        root_layout.addWidget(self._build_top_bar())
        root_layout.addWidget(self.stack, 1)
        self.setCentralWidget(root)

        # 连接信号：总览页的保存记录请求
        self.overview.record_requested.connect(self.save_record)

        # 采样定时器：700ms 刷新一次
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.refresh_samples)
        self.timer.start(700)

        # 时钟定时器：每秒更新一次
        self.clock_timer = QTimer(self)
        self.clock_timer.timeout.connect(self.update_clock)
        self.clock_timer.start(1000)

        self.update_clock()
        self.refresh_samples()

    def _build_top_bar(self) -> QWidget:
        """构建顶部导航栏。

        包含：应用标题、分组切换按钮（互斥）、时钟、右侧导航按钮。
        """
        bar = QWidget()
        bar.setObjectName("topBar")
        layout = QHBoxLayout(bar)
        layout.setContentsMargins(16, 10, 16, 10)
        layout.setSpacing(10)

        # 应用标题
        title = QLabel(APP_NAME)
        title.setObjectName("appTitle")
        layout.addWidget(title)

        # 分组切换按钮（互斥选择）
        self.group_buttons = QButtonGroup(self)
        self.group_buttons.setExclusive(True)
        for index, group_name in enumerate(GROUPS):
            button = QPushButton(group_name)
            button.setCheckable(True)
            button.clicked.connect(lambda checked=False, g=group_name: self.select_group(g))
            self.group_buttons.addButton(button, index)
            layout.addWidget(button)
            if index == 0:
                button.setChecked(True)

        layout.addStretch(1)

        # 实时时钟显示
        self.clock = QLabel("")
        self.clock.setStyleSheet("color:white;font-weight:600;")
        layout.addWidget(self.clock)

        # 右侧导航按钮
        right_nav = QWidget()
        right_nav.setObjectName("rightNav")
        right_layout = QHBoxLayout(right_nav)
        right_layout.setContentsMargins(0, 0, 0, 0)
        for text, page_index in (("记录", 1), ("趋势", 2), ("配方", 3), ("设置", 4)):
            button = QPushButton(text)
            button.clicked.connect(lambda checked=False, i=page_index: self.stack.setCurrentIndex(i))
            right_layout.addWidget(button)
        overview_button = QPushButton("总览")
        overview_button.clicked.connect(lambda: self.stack.setCurrentIndex(0))
        right_layout.addWidget(overview_button)
        layout.addWidget(right_nav)
        return bar

    def select_group(self, group_name: str) -> None:
        """切换当前显示的分组，并刷新总览页数据。"""
        self.overview.set_group(group_name)
        self.stack.setCurrentIndex(0)
        self.overview.update_samples(self.samples)

    def update_clock(self) -> None:
        """更新顶部时钟显示为当前系统时间。"""
        self.clock.setText(QDateTime.currentDateTime().toString("yyyy-MM-dd HH:mm:ss"))

    def refresh_samples(self) -> None:
        """定时采样刷新：采集 -> 状态判定 -> UI 更新。"""
        self.samples = self.engine.enrich(self.source.read_samples())
        self.overview.update_samples(self.samples)

    def save_record(self, sample) -> None:
        """将当前采样数据保存为手动记录，并刷新记录页面。"""
        record = ManualRecord(
            recorded_at=sample.sampled_at,
            display_group=sample.display_group,
            kettle_code=sample.kettle_code,
            weight=sample.weight,
            temperature=sample.temperature,
            material_code=sample.material_code,
            status=sample.status,
        )
        self.db.add_manual_record(record)
        self.records.refresh()
        self.statusBar().showMessage(f"已保存 {sample.kettle_code} 当前记录", 3000)
