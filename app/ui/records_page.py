"""手动记录页面。

展示用户手动保存的历史采样记录，以表格形式列出最近 500 条。
"""

from __future__ import annotations

from PySide6.QtWidgets import QLabel, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget

from app.db.database import Database


class RecordsPage(QWidget):
    """手动记录表格页面。

    从数据库读取 manual_records 表数据，以表格形式展示。
    """

    def __init__(self, db: Database):
        super().__init__()
        self.db = db

        # 页面标题
        self.title = QLabel("手动记录")
        self.title.setObjectName("pageTitle")

        # 7 列数据表格
        self.table = QTableWidget(0, 7)
        self.table.setHorizontalHeaderLabels(["时间", "分组", "反应釜", "重量", "温度", "物料", "状态"])

        # 空状态提示
        self.empty = QLabel("暂无记录")
        self.empty.setObjectName("emptyLabel")

        layout = QVBoxLayout(self)
        layout.addWidget(self.title)
        layout.addWidget(self.empty)
        layout.addWidget(self.table)
        self.refresh()

    def refresh(self) -> None:
        """从数据库重新加载记录并刷新表格显示。"""
        rows = self.db.list_manual_records()
        self.table.setRowCount(len(rows))

        # 无记录时显示空状态提示
        self.empty.setVisible(not rows)
        self.table.setVisible(bool(rows))

        for row_index, row in enumerate(rows):
            values = [
                row["recorded_at"],
                row["display_group"],
                row["kettle_code"],
                f"{row['weight']:.2f}",
                f"{row['temperature']:.2f}",
                row["material_code"] or "",
                row["status"],
            ]
            for col, value in enumerate(values):
                self.table.setItem(row_index, col, QTableWidgetItem(str(value)))
        self.table.resizeColumnsToContents()
