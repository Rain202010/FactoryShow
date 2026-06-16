"""自绘工艺流程图组件。

使用 QPainter 绘制反应釜工艺流程图，包括：
- 物料储罐（顶部）
- 输送管道（中部，加料时有动画虚线）
- 反应釜体（底部，显示编号、重量、温度）
"""

from __future__ import annotations

from PySide6.QtCore import QTimer, Qt
from PySide6.QtGui import QColor, QFont, QPainter, QPen
from PySide6.QtWidgets import QWidget

from app.acquisition.simulator import GROUP_MATERIALS
from app.models import KettleSample


class ProcessDiagram(QWidget):
    """自绘的工艺流程示意图。

    使用 QTimer 驱动虚线动画 offset，实现加料时管道流动效果。
    """

    def __init__(self):
        super().__init__()
        self.group_name = "1/2 号五种料"
        self.samples: dict[str, KettleSample] = {}

        # 虚线动画偏移量（用于加料时管道流动效果）
        self.offset = 0

        # 动画定时器：90ms 刷新一次
        self.timer = QTimer(self)
        self.timer.timeout.connect(self._tick)
        self.timer.start(90)

        self.setMinimumHeight(260)

    def set_group(self, group_name: str) -> None:
        """切换分组，触发重绘。"""
        self.group_name = group_name
        self.update()

    def update_samples(self, samples: dict[str, KettleSample]) -> None:
        """更新采样数据，触发重绘。"""
        self.samples = samples
        self.update()

    def _tick(self) -> None:
        """动画帧：更新虚线偏移，模拟管道流动效果。"""
        self.offset = (self.offset + 4) % 32
        self.update()

    def paintEvent(self, event) -> None:  # noqa: N802
        """Qt 绘制事件：绘制完整的工艺流程图。

        布局结构：
        1. 标题
        2. 物料储罐（水平排列）
        3. 输送管道（水平线，加料时叠加绿色虚线动画）
        4. 反应釜体（底部，显示编号/重量/温度）
        """
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        rect = self.rect().adjusted(16, 12, -16, -12)

        # 背景
        painter.fillRect(rect, QColor("#f8fafc"))

        # 标题
        title_font = QFont()
        title_font.setPointSize(13)
        title_font.setBold(True)
        painter.setFont(title_font)
        painter.setPen(QColor("#0f172a"))
        painter.drawText(rect.left() + 8, rect.top() + 24, f"{self.group_name} 模拟工艺图")

        # 物料储罐
        materials = GROUP_MATERIALS.get(self.group_name, ())
        active = any(s.status == "filling" for s in self.samples.values())
        material_y = rect.top() + 58
        tank_w = max(76, min(116, (rect.width() - 40) // max(len(materials), 1) - 8))
        for index, material in enumerate(materials):
            x = rect.left() + 10 + index * (tank_w + 10)
            # 每个物料用不同颜色区分
            color = QColor.fromHsv((index * 37 + 190) % 360, 120, 215)
            painter.setPen(QPen(QColor("#334155"), 1))
            painter.setBrush(color.lighter(145))
            painter.drawRoundedRect(x, material_y, tank_w, 38, 7, 7)
            painter.setPen(QColor("#0f172a"))
            painter.drawText(x + 8, material_y + 24, material)

        # 输送管道（水平线）
        pipe_y = material_y + 78
        painter.setPen(QPen(QColor("#cbd5e1"), 9, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        painter.drawLine(rect.left() + 20, pipe_y, rect.right() - 20, pipe_y)

        # 加料动画：绿色虚线叠加在管道上
        if active:
            pen = QPen(QColor("#22c55e"), 5, Qt.PenStyle.DashLine, Qt.PenCapStyle.RoundCap)
            pen.setDashPattern([6, 7])
            pen.setDashOffset(self.offset)
            painter.setPen(pen)
            painter.drawLine(rect.left() + 24, pipe_y, rect.right() - 24, pipe_y)

        # 反应釜体
        kettle_codes = list(self.samples.keys())
        if not kettle_codes:
            return

        kettle_w = min(160, max(120, (rect.width() - 40) // len(kettle_codes) - 16))
        start_x = rect.left() + (rect.width() - (kettle_w + 28) * len(kettle_codes)) // 2 + 12
        kettle_y = pipe_y + 50

        for index, code in enumerate(kettle_codes):
            sample = self.samples[code]
            x = start_x + index * (kettle_w + 28)

            # 釜体背景色：稳定=蓝色，其他=绿色
            fill = QColor("#dbeafe") if sample.status == "stable" else QColor("#bbf7d0")
            painter.setPen(QPen(QColor("#475569"), 1.5))
            painter.setBrush(fill)
            painter.drawRoundedRect(x, kettle_y, kettle_w, 88, 9, 9)

            # 竖直连接管道（灰色）
            painter.setPen(QPen(QColor("#94a3b8"), 7, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
            painter.drawLine(x + kettle_w // 2, pipe_y, x + kettle_w // 2, kettle_y)

            # 加料时竖直管道叠加绿色动画虚线
            if sample.status == "filling":
                painter.setPen(QPen(QColor("#22c55e"), 4, Qt.PenStyle.DashLine, Qt.PenCapStyle.RoundCap))
                painter.drawLine(x + kettle_w // 2, pipe_y, x + kettle_w // 2, kettle_y)

            # 釜体信息：编号、重量、温度
            painter.setPen(QColor("#0f172a"))
            painter.drawText(x + 12, kettle_y + 24, code)
            painter.drawText(x + 12, kettle_y + 48, f"{sample.weight:.1f} kg")
            painter.drawText(x + 12, kettle_y + 70, f"{sample.temperature:.1f} °C")
