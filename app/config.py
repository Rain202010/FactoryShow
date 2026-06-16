"""应用级全局配置常量。

集中管理路径和名称等全局可配置项，其余模块通过导入此模块获取配置值。
"""

from __future__ import annotations

from pathlib import Path

# 项目根目录（app/ 的父级）
BASE_DIR = Path(__file__).resolve().parent.parent

# 运行时数据目录（SQLite 数据库存放位置）
DATA_DIR = BASE_DIR / "data"

# SQLite 数据库文件路径
DB_PATH = DATA_DIR / "factory.db"

# 应用标题（显示在窗口标题栏和导航栏）
APP_NAME = "荣河工厂反应釜监控系统"
