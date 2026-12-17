from __future__ import annotations

import threading
import time
from datetime import datetime
from pathlib import Path

from PyQt6.QtCore import Qt, QThread, pyqtSignal, QStandardPaths
from PyQt6.QtGui import QAction, QIcon, QPainter, QPixmap
from PyQt6.QtWidgets import (
    QApplication,
    QCheckBox,
    QComboBox,
    QFileDialog,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QProgressBar,
    QPushButton,
    QSpinBox,
    QTableWidget,
    QTableWidgetItem,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from wifuker.models import NetworkInfo, OperationResult
from wifuker.resources import resource_path
from wifuker.services.engines import discover_engine, run_engine
from wifuker.services.network import analyze_capture, list_interfaces, passive_capture, passive_scan


class WifukerCentralWidget(QWidget):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        background_path = resource_path("resources/background.jpeg")
        self.background = QPixmap(str(background_path)) if background_path.exists() else QPixmap()

    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.fillRect(self.rect(), self.palette().window().color())
        if not self.background.isNull():
            scaled = self.background.scaled(
                self.size(),
                Qt.AspectRatioMode.KeepAspectRatioByExpanding,
                Qt.TransformationMode.SmoothTransformation,
            )
            x = (self.width() - scaled.width()) // 2
            y = (self.height() - scaled.height()) // 2
            painter.setOpacity(0.16)
            painter.drawPixmap(x, y, scaled)
        super().paintEvent(event)


class ScanWorker(QThread):
    network_found = pyqtSignal(object)
    status = pyqtSignal(str)
    progress = pyqtSignal(int)
    finished_scan = pyqtSignal(list)

    def __init__(self, interface: str, timeout: float, stop_event: threading.Event):
        super().__init__()
        self.interface = interface
        self.timeout = timeout
        self.stop_event = stop_event

    def run(self) -> None:
        try:
            self.status.emit("Scanning for beacon and probe-response frames...")
            networks = passive_scan(
                self.interface,
                self.timeout,
                self.stop_event,
                lambda network: self.network_found.emit(network),
            )
            self.progress.emit(100)
            self.finished_scan.emit(networks)
        except Exception as exc:
            self.status.emit(f"Scan failed: {exc}")
            self.finished_scan.emit([])


class CaptureWorker(QThread):
    status = pyqtSignal(str)
    completed = pyqtSignal(object)

    def __init__(
        self,
        interface: str,
        bssid: str,
        timeout: float,
        output_path: Path,
        stop_event: threading.Event,
    ):
        super().__init__()
        self.interface = interface
        self.bssid = bssid
        self.timeout = timeout
        self.output_path = output_path
        self.stop_event = stop_event

    def run(self) -> None:
        self.status.emit("Capturing passive packets for the selected BSSID...")
        result = passive_capture(
            self.interface,
            self.bssid,
            self.timeout,
            self.output_path,
            self.stop_event,
        )
        self.completed.emit(result)


class EngineWorker(QThread):
    status = pyqtSignal(str)
    completed = pyqtSignal(object)

    def __init__(self, engine, capture_path: Path, wordlist_path: Path):
        super().__init__()
        self.engine = engine
        self.capture_path = capture_path
        self.wordlist_path = wordlist_path

    def run(self) -> None:
        result = run_engine(
            self.engine,
            self.capture_path,
            self.wordlist_path,
            lambda line: self.status.emit(line),
        )
        self.completed.emit(result)


class WifukerMainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Wifuker")
        self.resize(980, 680)
        self.worker: QThread | None = None
        self.stop_event = threading.Event()
        self.networks: dict[str, NetworkInfo] = {}

        central = WifukerCentralWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        form = QFormLayout()
        self.interface = QComboBox()
        self.interface.addItems(list_interfaces())
        if self.interface.count() == 0:
            self.interface.addItem("No WLAN interface found")
        interface_row = QHBoxLayout()
        interface_row.addWidget(self.interface, 1)
        self.refresh_interface_button = QPushButton("Refresh")
        interface_row.addWidget(self.refresh_interface_button)
        form.addRow("WLAN Interface", interface_row)

        duration_row = QHBoxLayout()
        self.scan_timeout = QSpinBox()
        self.scan_timeout.setRange(1, 120)
        self.scan_timeout.setValue(10)
        self.capture_timeout = QSpinBox()
        self.capture_timeout.setRange(1, 300)
        self.capture_timeout.setValue(30)
        duration_row.addWidget(QLabel("Scan seconds"))
        duration_row.addWidget(self.scan_timeout)
        duration_row.addWidget(QLabel("Capture seconds"))
        duration_row.addWidget(self.capture_timeout)
        form.addRow("Duration", duration_row)
        layout.addLayout(form)

        engine_form = QFormLayout()
        self.capture_path = QLineEdit()
        capture_browse = QPushButton("Browse Capture")
        capture_row = QHBoxLayout()
        capture_row.addWidget(self.capture_path)
        capture_row.addWidget(capture_browse)
        engine_form.addRow("Capture", capture_row)

        self.wordlist_path = QLineEdit()
        wordlist_browse = QPushButton("Browse Wordlist")
        wordlist_row = QHBoxLayout()
        wordlist_row.addWidget(self.wordlist_path)
        wordlist_row.addWidget(wordlist_browse)
        engine_form.addRow("Wordlist", wordlist_row)

        self.engine_choice = QComboBox()
        self.engine_choice.addItems(["Aircrack-ng", "Hashcat"])
        engine_form.addRow("Engine", self.engine_choice)

        self.authorized_check = QCheckBox("I have authorization to test this capture")
        engine_form.addRow("Authorization", self.authorized_check)

        self.engine_button = QPushButton("Run Selected Engine")
        engine_form.addRow("Action", self.engine_button)
        layout.addLayout(engine_form)

        capture_browse.clicked.connect(self.choose_capture)
        wordlist_browse.clicked.connect(self.choose_wordlist)
        self.engine_button.clicked.connect(self.run_selected_engine)
        self.refresh_interface_button.clicked.connect(self.refresh_interfaces)

        actions = QHBoxLayout()
        self.scan_button = QPushButton("Scan")
        self.stop_button = QPushButton("Stop")
        self.capture_button = QPushButton("Capture Selected")
        self.stop_button.setEnabled(False)
        actions.addWidget(self.scan_button)
        actions.addWidget(self.stop_button)
        actions.addWidget(self.capture_button)
        actions.addStretch()
        layout.addLayout(actions)

        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels(["SSID", "BSSID", "Channel", "Signal", "Security"])
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        layout.addWidget(self.table)

        self.progress = QProgressBar()
        self.progress.setRange(0, 100)
        self.progress.setValue(0)
        layout.addWidget(self.progress)

        self.log = QTextEdit()
        self.log.setReadOnly(True)
        layout.addWidget(self.log)

        self.scan_button.clicked.connect(self.start_scan)
        self.stop_button.clicked.connect(self.stop_worker)
        self.capture_button.clicked.connect(self.start_capture)

        icon_path = resource_path("resources/icon.png")
        if icon_path.exists():
            self.setWindowIcon(QIcon(str(icon_path)))

        style_path = resource_path("resources/style.qss")
        if style_path.exists():
            self.setStyleSheet(style_path.read_text(encoding="utf-8"))

        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close)
        self.menuBar().addAction(exit_action)

        sample_action = QAction("Analyze PTW Sample", self)
        sample_action.triggered.connect(self.analyze_ptw_sample)
        self.menuBar().addAction(sample_action)

    def append_log(self, message: str) -> None:
        stamp = datetime.now().strftime("%H:%M:%S")
        self.log.append(f"[{stamp}] {message}")

    def set_running(self, running: bool) -> None:
        self.scan_button.setEnabled(not running)
        self.stop_button.setEnabled(running)
        self.capture_button.setEnabled(not running)
        self.engine_button.setEnabled(not running)

    def choose_capture(self) -> None:
        path, _ = QFileDialog.getOpenFileName(
            self,
            "Select Capture",
            "",
            "Packet captures (*.pcap *.cap);;All files (*.*)",
        )
        if path:
            self.capture_path.setText(path)

    def choose_wordlist(self) -> None:
        path, _ = QFileDialog.getOpenFileName(
            self,
            "Select Wordlist",
            "",
            "Text files (*.txt *.dict);;All files (*.*)",
        )
        if path:
            self.wordlist_path.setText(path)

    def run_selected_engine(self) -> None:
        if not self.authorized_check.isChecked():
            QMessageBox.warning(
                self,
                "Authorization Required",
                "Confirm that you have authorization before running an external engine.",
            )
            return

        capture = Path(self.capture_path.text().strip())
        wordlist = Path(self.wordlist_path.text().strip())
        if not capture.is_file():
            QMessageBox.warning(self, "Capture Missing", "Select an existing capture file.")
            return
        if not wordlist.is_file():
            QMessageBox.warning(self, "Wordlist Missing", "Select an existing wordlist file.")
            return

        engine_name = "aircrack-ng" if self.engine_choice.currentIndex() == 0 else "hashcat"
        engine = discover_engine(engine_name)
        if engine is None:
            QMessageBox.warning(
                self,
                "Engine Not Found",
                f"{engine_name} was not found in PATH or the local engines directory.",
            )
            return

        confirm = QMessageBox.question(
            self,
            "Run External Engine",
            f"Run {engine_name} against the selected authorized capture?",
        )
        if confirm != QMessageBox.StandardButton.Yes:
            return

        self.set_running(True)
        self.append_log(f"Starting {engine_name}: {engine.executable}")
        self.worker = EngineWorker(engine, capture, wordlist)
        self.worker.status.connect(self.append_log)
        self.worker.completed.connect(self.finish_engine)
        self.worker.start()

    def finish_engine(self, result) -> None:
        self.set_running(False)
        self.append_log(result.message)

    def refresh_interfaces(self) -> None:
        self.interface.clear()
        interfaces = list_interfaces()
        if interfaces:
            self.interface.addItems(interfaces)
            self.append_log(f"Found {len(interfaces)} WLAN interface(s).")
        else:
            self.interface.addItem("No WLAN interface found")
            self.append_log("No WLAN interface found. Check Wi-Fi and Npcap.")

    def start_scan(self) -> None:
        interface = self.interface.currentText()
        if interface == "No interfaces found" or interface == "No WLAN interface found":
            QMessageBox.warning(self, "No Interface", "No network interfaces were detected.")
            return

        self.stop_event = threading.Event()
        self.networks.clear()
        self.table.setRowCount(0)
        self.progress.setValue(0)
        self.set_running(True)
        self.append_log("Starting passive scan.")

        self.worker = ScanWorker(interface, float(self.scan_timeout.value()), self.stop_event)
        self.worker.network_found.connect(self.add_network)
        self.worker.status.connect(self.append_log)
        self.worker.progress.connect(self.progress.setValue)
        self.worker.finished_scan.connect(self.finish_scan)
        self.worker.start()

    def finish_scan(self, networks: list[NetworkInfo]) -> None:
        self.set_running(False)
        self.append_log(f"Scan complete. {len(networks)} network(s) found.")

    def stop_worker(self) -> None:
        self.stop_event.set()
        self.append_log("Stop requested.")

    def add_network(self, network: NetworkInfo) -> None:
        self.networks[network.bssid] = network
        row = self.table.rowCount()
        self.table.insertRow(row)
        values = [
            network.ssid,
            network.bssid,
            str(network.channel) if network.channel is not None else "",
            str(network.signal) if network.signal is not None else "",
            network.security,
        ]
        for column, value in enumerate(values):
            self.table.setItem(row, column, QTableWidgetItem(value))

    def start_capture(self) -> None:
        rows = self.table.selectionModel().selectedRows()
        if not rows:
            QMessageBox.warning(self, "No Network", "Select a network before capture.")
            return

        row = rows[0].row()
        bssid = self.table.item(row, 1).text()
        interface = self.interface.currentText()
        timestamp = time.strftime("%Y%m%d-%H%M%S")
        app_data = QStandardPaths.writableLocation(QStandardPaths.StandardLocation.AppLocalDataLocation)
        capture_dir = Path(app_data) / "captures" if app_data else Path.cwd() / "captures"
        output_path = capture_dir / f"{bssid.replace(':', '-')}-{timestamp}.pcap"

        self.stop_event = threading.Event()
        self.set_running(True)
        self.append_log(f"Starting passive capture for {bssid}.")

        self.worker = CaptureWorker(
            interface,
            bssid,
            float(self.capture_timeout.value()),
            output_path,
            self.stop_event,
        )
        self.worker.status.connect(self.append_log)
        self.worker.completed.connect(self.finish_capture)
        self.worker.start()

    def finish_capture(self, result: OperationResult) -> None:
        self.set_running(False)
        self.append_log(result.message)
        if result.output_path:
            self.append_log(f"Saved capture: {result.output_path}")

    def analyze_ptw_sample(self) -> None:
        sample_path = resource_path("Samples/ptw.cap")
        if not sample_path.exists():
            QMessageBox.information(self, "Sample Not Found", "The PTW sample capture is not available.")
            return

        summary = analyze_capture(sample_path)
        QMessageBox.information(
            self,
            "Capture Analysis",
            f"File: {sample_path.name}\nPackets: {summary.packet_count}\n"
            f"Dot11 frames: {summary.dot11_count}\nBSSIDs: {summary.bssid_count}\n"
            f"Format: {summary.format_name}",
        )

    def closeEvent(self, event) -> None:
        self.stop_event.set()
        if self.worker is not None and self.worker.isRunning():
            self.worker.wait(1000)
        event.accept()
