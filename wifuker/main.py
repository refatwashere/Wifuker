import sys

from PyQt6.QtWidgets import QApplication

from wifuker.main_window import WifukerMainWindow


def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("Wifuker")
    window = WifukerMainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
