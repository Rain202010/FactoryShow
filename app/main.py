"""QML application entry point for the final reactor-monitoring design."""

from __future__ import annotations

import sys

from PySide6.QtCore import QUrl
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine
from PySide6.QtQuickControls2 import QQuickStyle

from app.acquisition.simulator import SimulatorSource
from app.config import APP_NAME, BASE_DIR, DB_PATH
from app.controller import AppController
from app.db.database import Database
from app.db.seed import seed_defaults


def main() -> int:
    db = Database(DB_PATH)
    seed_defaults(db)
    QQuickStyle.setStyle("Basic")
    app = QGuiApplication(sys.argv)
    app.setApplicationName(APP_NAME)
    app.setOrganizationName("山西虎跃电子科技有限公司")

    controller = AppController(db, SimulatorSource())
    engine = QQmlApplicationEngine()
    engine.rootContext().setContextProperty("controller", controller)
    qml_path = BASE_DIR / "app" / "ui" / "qml" / "Main.qml"
    engine.load(QUrl.fromLocalFile(str(qml_path)))
    if not engine.rootObjects():
        db.close()
        return 1

    exit_code = app.exec()
    db.close()
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
