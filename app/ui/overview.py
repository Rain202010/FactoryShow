"""总览页面。

按分组展示反应釜的工艺流程图和实时数据卡片。
支持分组切换和动态创建/销毁反应釜卡片。
"""

from __future__ import annotations

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QGridLayout, QLabel, QVBoxLayout, QWidget

from app.models import KettleSample
from app.ui.widgets.kettle_widget import KettleCard
from app.ui.widgets.process_diagram import ProcessDiagram


class OverviewPage(QWidget):
    """总览页面：工艺流程图 + 反应釜卡片网格。

    通过 record_requested 信号将用户点击保存按钮的事件传递给主窗口。
    """

    # 用户点击保存按钮时发射，携带当前 KettleSample 数据
    record_requested = Signal(object)

    def __init__(self):
        super().__init__()
        self.group_name = "1/2 号五种料"

        # 分组标题
        self.title = QLabel(self.group_name)
        self.title.setObjectName("pageTitle")

        # 自绘工艺流程图
        self.diagram = ProcessDiagram()

        # 反应釜卡片网格
        self.cards_layout = QGridLayout()
        self.cards: dict[str, KettleCard] = {}

        # 页面布局
        layout = QVBoxLayout(self)
        layout.addWidget(self.title)
        layout.addWidget(self.diagram)
        layout.addLayout(self.cards_layout)
        layout.addStretch(1)

    def set_group(self, group_name: str) -> None:
        """切换当前分组，清除所有旧卡片并重置流程图。"""
        self.group_name = group_name
        self.title.setText(group_name)
        self.diagram.set_group(group_name)
        self._clear_cards()

    def update_samples(self, all_samples: dict[str, KettleSample]) -> None:
        """根据当前分组筛选采样数据，更新流程图和卡片。

        如果所属分组的卡片尚不存在，则动态创建。
        """
        group_samples = {
            code: sample for code, sample in all_samples.items() if sample.display_group == self.group_name
        }
        self.diagram.update_samples(group_samples)
        for index, (code, sample) in enumerate(group_samples.items()):
            card = self.cards.get(code)
            if card is None:
                # 动态创建新的反应釜卡片
                card = KettleCard(code)
                card.record_requested.connect(self.record_requested.emit)
                self.cards[code] = card
                self.cards_layout.addWidget(card, 0, index)
            card.update_sample(sample)

    def _clear_cards(self) -> None:
        """清除所有反应釜卡片控件。"""
        while self.cards_layout.count():
            item = self.cards_layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()
        self.cards.clear()
