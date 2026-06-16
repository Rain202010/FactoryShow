"""Render the QML application to PNG for headless visual verification."""

from __future__ import annotations

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from PySide6.QtCore import QTimer, QUrl
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine
from PySide6.QtQuickControls2 import QQuickStyle

from app.acquisition.simulator import SimulatorSource
from app.config import BASE_DIR, DB_PATH
from app.controller import AppController
from app.db.database import Database
from app.db.seed import seed_defaults


def main() -> int:
    page = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    output = Path(sys.argv[2]) if len(sys.argv) > 2 else BASE_DIR / "artifacts" / f"page-{page}.png"
    output.parent.mkdir(parents=True, exist_ok=True)

    db = Database(DB_PATH)
    seed_defaults(db)
    QQuickStyle.setStyle("Basic")
    app = QGuiApplication([])
    controller = AppController(db, SimulatorSource())
    engine = QQmlApplicationEngine()
    engine.rootContext().setContextProperty("controller", controller)
    engine.load(QUrl.fromLocalFile(str(BASE_DIR / "app" / "ui" / "qml" / "Main.qml")))
    if not engine.rootObjects():
        db.close()
        return 1
    window = engine.rootObjects()[0]
    window.setProperty("currentPage", page)

    def capture() -> None:
        image = window.grabWindow()
        image.save(str(output))
        app.quit()

    QTimer.singleShot(1800, capture)
    result = app.exec()
    db.close()
    return result


if __name__ == "__main__":
    raise SystemExit(main())
