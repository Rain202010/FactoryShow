"""反应釜卡片组件。

以卡片形式展示单个反应釜的实时数据：
重量、温度、物料、状态、阀门、搅拌，并提供保存按钮。
"""

from __future__ import annotations

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QFrame, QGridLayout, QLabel, QPushButton, QVBoxLayout

from app.models import KettleSample


class KettleCard(QFrame):
    """单个反应釜的信息卡片。

    通过 Qt 动态属性 state 切换样式（stable / running / offline）。
    点击保存按钮时发射 record_requested 信号。
    """

    # 点击保存按钮时发射，携带当前 KettleSample 数据
    record_requested = Signal(object)

    def __init__(self, kettle_code: str):
        super().__init__()
        self.kettle_code = kettle_code
        self.current_sample: KettleSample | None = None
        self.setObjectName("kettleCard")
        self.setFrameShape(QFrame.Shape.StyledPanel)

        # 标题（反应釜编号）
        self.title = QLabel(kettle_code)
        self.title.setObjectName("kettleTitle")

        # 数值显示（重量、温度）
        self.weight = QLabel("-- kg")
        self.weight.setObjectName("metricValue")
        self.temp = QLabel("-- °C")
        self.temp.setObjectName("metricValue")

        # 状态信息标签
        self.material = QLabel("物料：--")
        self.status = QLabel("状态：--")
        self.valve = QLabel("阀门：--")
        self.mixer = QLabel("搅拌：--")

        # 保存按钮
        self.record_button = QPushButton("保存当前记录")
        self.record_button.clicked.connect(self._emit_record)

        # 重量/温度网格布局
        grid = QGridLayout()
        grid.addWidget(QLabel("重量"), 0, 0)
        grid.addWidget(self.weight, 0, 1)
        grid.addWidget(QLabel("温度"), 1, 0)
        grid.addWidget(self.temp, 1, 1)

        # 卡片整体布局
        layout = QVBoxLayout(self)
        layout.addWidget(self.title)
        layout.addLayout(grid)
        layout.addWidget(self.material)
        layout.addWidget(self.status)
        layout.addWidget(self.valve)
        layout.addWidget(self.mixer)
        layout.addStretch(1)
        layout.addWidget(self.record_button)

    def update_sample(self, sample: KettleSample) -> None:
        """根据最新采样数据更新卡片显示。

        根据状态设置不同的样式属性：
        - offline → 离线样式
        - filling → 运行中样式（绿色边框）
        - stable  → 默认样式
        """
        self.current_sample = sample

        # 更新数值显示
        self.weight.setText(f"{sample.weight:.2f} kg")
        self.temp.setText(f"{sample.temperature:.2f} °C")
        self.material.setText(f"物料：{sample.material_code or '--'}")

        # 根据状态设置文本和样式类
        if sample.status == "offline":
            status_text = "离线"
            state_class = "offline"
        elif sample.status == "filling":
            status_text = "模拟加料中"
            state_class = "running"
        else:
            status_text = "稳定"
            state_class = "stable"

        self.status.setText(f"状态：{status_text}")
        self.valve.setText("阀门：推断打开" if sample.status == "filling" else "阀门：关闭")
        self.mixer.setText("搅拌：动" if sample.status == "filling" else "搅拌：停")

        # 通过动态属性切换样式（触发 QSS 中的 [state="..."] 选择器）
        self.setProperty("state", state_class)
        self.style().unpolish(self)
        self.style().polish(self)

    def _emit_record(self) -> None:
        """发射保存记录信号（内部方法）。"""
        if self.current_sample is not None:
            self.record_requested.emit(self.current_sample)
