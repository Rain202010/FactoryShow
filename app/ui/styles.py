"""全局 QSS 样式表。

定义整个应用的视觉风格，包括颜色、间距、字体等。
通过 Qt 样式表（类似 CSS）机制应用到所有控件。
"""

APP_STYLE = """
QMainWindow {
    background: #e5e7eb;
}
QWidget {
    font-family: "Microsoft YaHei", "PingFang SC", Arial;
    font-size: 14px;
    color: #0f172a;
}

/* 顶部导航栏 */
#topBar {
    background: #0f766e;
    border-bottom: 1px solid #115e59;
}
#appTitle {
    color: white;
    font-size: 18px;
    font-weight: 700;
}

/* 通用按钮 */
QPushButton {
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    padding: 7px 12px;
}
QPushButton:hover {
    background: #e0f2fe;
}
QPushButton:checked {
    background: #22c55e;
    color: #052e16;
    border-color: #16a34a;
    font-weight: 700;
}

/* 右侧导航按钮 */
#rightNav QPushButton {
    min-width: 62px;
}

/* 页面标题 */
#pageTitle {
    font-size: 20px;
    font-weight: 700;
    padding: 8px 2px;
}

/* 反应釜卡片 */
#kettleCard {
    background: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 8px;
    min-height: 210px;
}
#kettleCard[state="running"] {
    border: 2px solid #22c55e;
    background: #f0fdf4;
}
#kettleCard[state="offline"] {
    background: #f1f5f9;
    color: #64748b;
}

/* 卡片内的标题和数值 */
#kettleTitle {
    font-size: 18px;
    font-weight: 700;
}
#metricValue {
    font-size: 22px;
    font-weight: 700;
    color: #0f766e;
}

/* 空状态提示 */
#emptyLabel {
    color: #64748b;
    padding: 24px;
}

/* 正文文本 */
#bodyText {
    color: #334155;
    line-height: 1.4;
}

/* 表格 */
QTableWidget {
    background: white;
    gridline-color: #e2e8f0;
    border: 1px solid #cbd5e1;
}
QHeaderView::section {
    background: #f1f5f9;
    border: 1px solid #cbd5e1;
    padding: 6px;
    font-weight: 700;
}
"""
