import sys
import time

from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import QApplication, QSplashScreen

from wifuker.main_window import WifukerMainWindow
from wifuker.resources import resource_path


def main() -> int:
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

    window = WifukerMainWindow()
    window.show()
    if splash is not None:
        splash.finish(window)
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
