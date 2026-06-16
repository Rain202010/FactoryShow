"""占位页面组件。

用于趋势、配方、设置等尚未实现完整功能的页面，
展示标题和说明文字，后续可替换为完整实现。
"""

from __future__ import annotations

from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget


class SimplePage(QWidget):
    """简单的占位页面：标题 + 说明文字。"""

    def __init__(self, title: str, body: str):
        super().__init__()
        title_label = QLabel(title)
        title_label.setObjectName("pageTitle")
        body_label = QLabel(body)
        body_label.setWordWrap(True)
        body_label.setObjectName("bodyText")
        layout = QVBoxLayout(self)
        layout.addWidget(title_label)
        layout.addWidget(body_label)
        layout.addStretch(1)
