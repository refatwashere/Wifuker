from pathlib import Path

from wifuker.services.network import analyze_capture


def test_analyze_ptw_sample():
    sample = Path(__file__).resolve().parents[1] / "Samples" / "ptw.cap"
    summary = analyze_capture(sample)

    assert summary.packet_count > 0
    assert summary.dot11_count > 0
    assert summary.bssid_count > 0
    assert summary.format_name == "PCAP-compatible"


def test_analyze_missing_capture(tmp_path):
    import pytest

    from wifuker.services.network import analyze_capture

    with pytest.raises(FileNotFoundError):
        analyze_capture(tmp_path / "missing.pcap")
