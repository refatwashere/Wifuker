from dataclasses import dataclass


@dataclass(frozen=True)
class CaptureSummary:
    packet_count: int
    dot11_count: int
    bssid_count: int
    format_name: str
