from __future__ import annotations

import os
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from collections.abc import Callable


@dataclass(frozen=True)
class EngineInfo:
    name: str
    executable: Path


@dataclass(frozen=True)
class EngineResult:
    success: bool
    found: bool
    exit_code: int | None
    message: str


def _workspace_engine_root() -> Path:
    bundled_root = getattr(sys, "_MEIPASS", None)
    if bundled_root:
        return Path(bundled_root) / "engines"
    return Path(__file__).resolve().parents[2] / "engines"


def discover_engine(name: str) -> EngineInfo | None:
    name = name.lower()
    if name not in {"aircrack-ng", "hashcat"}:
        return None

    if os.name == "nt":
        candidates = (
            _workspace_engine_root() / "windows" / "aircrack-ng.exe",
            _workspace_engine_root() / "windows" / "aircrack-ng" / "aircrack-ng.exe",
        ) if name == "aircrack-ng" else (
            _workspace_engine_root() / "windows" / "hashcat.exe",
            _workspace_engine_root() / "windows" / "hashcat" / "hashcat.exe",
        )
    else:
        candidates = (
            _workspace_engine_root() / "linux" / "aircrack-ng" / "aircrack-ng",
            _workspace_engine_root() / "linux" / "aircrack-ng",
        ) if name == "aircrack-ng" else (
            _workspace_engine_root() / "linux" / "hashcat" / "hashcat",
            _workspace_engine_root() / "linux" / "hashcat",
        )

    for candidate in candidates:
        if candidate.is_file():
            return EngineInfo(name, candidate)

    resolved = shutil.which(name)
    if resolved:
        return EngineInfo(name, Path(resolved))
    return None


def build_engine_command(
    engine: EngineInfo,
    capture_path: Path,
    wordlist_path: Path,
) -> list[str]:
    if not capture_path.is_file():
        raise FileNotFoundError(f"Capture not found: {capture_path}")
    if not wordlist_path.is_file():
        raise FileNotFoundError(f"Wordlist not found: {wordlist_path}")

    if engine.name == "aircrack-ng":
        return [str(engine.executable), "-w", str(wordlist_path), str(capture_path)]
    return [
        str(engine.executable),
        "-m",
        "22000",
        str(capture_path),
        str(wordlist_path),
        "--status",
    ]


def run_engine(
    engine: EngineInfo,
    capture_path: Path,
    wordlist_path: Path,
    on_output: Callable[[str], None] | None = None,
) -> EngineResult:
    if not engine.executable.is_file():
        return EngineResult(False, False, None, f"Engine not found: {engine.name}")

    command = build_engine_command(engine, capture_path, wordlist_path)
    try:
        process = subprocess.Popen(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            errors="replace",
            cwd=str(capture_path.parent),
        )
    except (OSError, subprocess.SubprocessError) as exc:
        return EngineResult(False, True, None, f"Could not start {engine.name}: {exc}")

    assert process.stdout is not None
    for line in process.stdout:
        if on_output:
            on_output(line.rstrip())

    exit_code = process.wait()
    output = ""
    if exit_code == 0:
        return EngineResult(True, True, exit_code, f"{engine.name} completed successfully.")
    return EngineResult(False, True, exit_code, f"{engine.name} exited with code {exit_code}.")
