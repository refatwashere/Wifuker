import sys
import time
import traceback
from pathlib import Path

from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import QApplication, QSplashScreen

from wifuker.main_window import WifukerMainWindow
from wifuker.resources import resource_path


def startup_log_path() -> Path:
    from PyQt6.QtCore import QStandardPaths

    app_data = QStandardPaths.writableLocation(
        QStandardPaths.StandardLocation.AppLocalDataLocation
    )
    root = Path(app_data) if app_data else Path.cwd()
    root.mkdir(parents=True, exist_ok=True)
    return root / "startup.log"


def install_exception_handler() -> None:
    log_path = startup_log_path()

    def handle_exception(exc_type, exc_value, exc_traceback) -> None:
        if issubclass(exc_type, KeyboardInterrupt):
            sys.__excepthook__(exc_type, exc_value, exc_traceback)
            return
        with log_path.open("a", encoding="utf-8") as log:
            log.write("".join(traceback.format_exception(
                exc_type, exc_value, exc_traceback
            )))

    sys.excepthook = handle_exception


def main() -> int:
    install_exception_handler()
    app = QApplication(sys.argv)
    app.setApplicationName("Wifuker")
    app.setApplicationDisplayName("Wifuker")

    icon_path = resource_path("resources/icon.ico")
    if icon_path.exists():
        from PyQt6.QtGui import QIcon
        app.setWindowIcon(QIcon(str(icon_path)))

    splash = None
    splash_path = resource_path("resources/splash.png")
    if splash_path.exists():
        splash = QSplashScreen(QPixmap(str(splash_path)))
        splash.show()
        app.processEvents()
        time.sleep(1.2)

    try:
        window = WifukerMainWindow()
    except Exception:
        traceback.print_exc()
        return 1
    window.show()
    if splash is not None:
        splash.finish(window)
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
