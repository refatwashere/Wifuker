from __future__ import annotations

import re
import threading
from collections.abc import Callable
from pathlib import Path

from scapy.all import Dot11, Dot11Beacon, Dot11Elt, Dot11ProbeResp, get_if_list, sniff, wrpcap

from wifuker.capture import CaptureSummary
from wifuker.models import NetworkInfo, OperationResult

_BSSID_PATTERN = re.compile(r"^(?:[0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}$")


def normalize_bssid(value: str) -> str:
    value = value.strip().lower()
    if not _BSSID_PATTERN.fullmatch(value):
        raise ValueError("Invalid BSSID. Use a format such as aa:bb:cc:dd:ee:ff.")
    return value


def list_interfaces() -> list[str]:
    try:
        interfaces = get_if_list()
    except Exception:
        return []
    return sorted(name for name in interfaces if name)


def security_name(packet: object) -> str:
    if not isinstance(packet, (Dot11Beacon, Dot11ProbeResp)):
        return "Unknown"

    try:
        element = packet.getlayer(Dot11Elt)
        has_rsn = False
        has_wpa = False
        while isinstance(element, Dot11Elt):
            if element.ID == 48:
                has_rsn = True
            if element.ID == 221:
                payload = bytes(element.info)
                if b"P\x00\xf2\x04" in payload:
                    has_wpa = True
            element = element.payload if isinstance(element.payload, Dot11Elt) else None

        if has_rsn:
            return "WPA2/WPA3"
        if has_wpa:
            return "WPA/WPA2"
        return "Open"
    except Exception:
        return "Unknown"


def _channel(packet: object) -> int | None:
    try:
        element = packet.getlayer(Dot11Elt)
        while isinstance(element, Dot11Elt):
            if element.ID == 3 and len(element.info) == 1:
                return int(element.info[0])
            element = element.payload if isinstance(element.payload, Dot11Elt) else None
    except Exception:
        pass
    return None


def passive_scan(
    interface: str,
    timeout: float,
    stop_event: threading.Event,
    on_network: Callable[[NetworkInfo], None],
) -> list[NetworkInfo]:
    if not interface:
        raise ValueError("No interface selected.")

    discovered: dict[str, NetworkInfo] = {}

    def handle_packet(packet: object) -> None:
        if stop_event.is_set():
            return
        if not isinstance(packet, (Dot11Beacon, Dot11ProbeResp)):
            return
        if not hasattr(packet, "Dot11"):
            return

        dot11 = packet.getlayer(Dot11)
        if dot11 is None or not dot11.addr3:
            return

        bssid = normalize_bssid(dot11.addr3)
        ssid = ""
        for element in packet.iter_payloads():
            if isinstance(element, Dot11Elt) and element.ID == 0:
                ssid = element.info.decode("utf-8", errors="replace")
                break

        signal = getattr(packet, "dBm_AntSignal", None)
        network = NetworkInfo(
            ssid=ssid or "<hidden>",
            bssid=bssid,
            channel=_channel(packet),
            signal=int(signal) if isinstance(signal, (int, float)) else None,
            security=security_name(packet),
        )
        if bssid not in discovered:
            discovered[bssid] = network
            on_network(network)

    sniff(
        iface=interface,
        prn=handle_packet,
        timeout=max(1.0, float(timeout)),
        store=False,
        stop_filter=lambda packet: stop_event.is_set(),
    )
    return list(discovered.values())


def passive_capture(
    interface: str,
    bssid: str,
    timeout: float,
    output_path: Path,
    stop_event: threading.Event,
) -> OperationResult:
    if not interface:
        return OperationResult(False, "No interface selected.")

    try:
        target = normalize_bssid(bssid)
    except ValueError as exc:
        return OperationResult(False, str(exc))

    packets: list[object] = []

    def handle_packet(packet: object) -> None:
        if stop_event.is_set():
            return
        dot11 = packet.getlayer(Dot11) if hasattr(packet, "getlayer") else None
        if dot11 is not None:
            addresses = (dot11.addr1, dot11.addr2, dot11.addr3)
            if any(address and address.lower() == target for address in addresses):
                packets.append(packet)

    sniff(
        iface=interface,
        prn=handle_packet,
        timeout=max(1.0, float(timeout)),
        store=False,
        stop_filter=lambda packet: stop_event.is_set(),
    )

    if not packets:
        return OperationResult(False, "No packets were captured for the selected BSSID.")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    wrpcap(str(output_path), packets)
    return OperationResult(True, f"Captured {len(packets)} passive packets.", str(output_path))


def analyze_capture(path: Path) -> CaptureSummary:
    """Return non-destructive packet and BSSID counts for a PCAP-compatible file."""
    if not path.exists():
        raise FileNotFoundError(f"Capture does not exist: {path}")

    packet_count = 0
    dot11_count = 0
    bssids: set[str] = set()

    from scapy.utils import PcapReader

    reader = PcapReader(str(path))
    try:
        for packet in reader:
            packet_count += 1
            dot11 = packet.getlayer(Dot11) if hasattr(packet, "getlayer") else None
            if dot11 is not None:
                dot11_count += 1
                if getattr(dot11, "addr3", None):
                    bssids.add(str(dot11.addr3).lower())
    finally:
        reader.close()

    return CaptureSummary(
        packet_count=packet_count,
        dot11_count=dot11_count,
        bssid_count=len(bssids),
        format_name="PCAP-compatible",
    )
