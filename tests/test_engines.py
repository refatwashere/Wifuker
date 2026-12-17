from pathlib import Path

import pytest

from wifuker.services.engines import (
    EngineInfo,
    build_engine_command,
    discover_engine,
)


def test_discover_engine_returns_none_when_not_installed(monkeypatch):
    monkeypatch.setattr("wifuker.services.engines.os.name", "nt", raising=False)
    monkeypatch.setattr("wifuker.services.engines.shutil.which", lambda name: None)
    assert discover_engine("aircrack-ng") is None
    assert discover_engine("hashcat") is None


def test_discover_engine_rejects_unknown_name():
    assert discover_engine("other") is None


def test_build_aircrack_command(tmp_path: Path):
    capture = tmp_path / "authorized.pcap"
    wordlist = tmp_path / "authorized.txt"
    capture.write_bytes(b"pcap")
    wordlist.write_text("test-password\n", encoding="utf-8")

    engine = EngineInfo("aircrack-ng", tmp_path / "aircrack-ng.exe")
    command = build_engine_command(engine, capture, wordlist)

    assert command == [
        str(engine.executable),
        "-w",
        str(wordlist),
        str(capture),
    ]


def test_build_hashcat_command(tmp_path: Path):
    capture = tmp_path / "authorized.pcap"
    wordlist = tmp_path / "authorized.txt"
    capture.write_bytes(b"pcap")
    wordlist.write_text("test-password\n", encoding="utf-8")

    engine = EngineInfo("hashcat", tmp_path / "hashcat.exe")
    command = build_engine_command(engine, capture, wordlist)

    assert command == [
        str(engine.executable),
        "-m",
        "22000",
        str(capture),
        str(wordlist),
        "--status",
    ]


def test_build_engine_command_rejects_missing_capture(tmp_path: Path):
    engine = EngineInfo("aircrack-ng", tmp_path / "aircrack-ng.exe")
    with pytest.raises(FileNotFoundError):
        build_engine_command(engine, tmp_path / "missing.pcap", tmp_path / "words.txt")
