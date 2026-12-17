from dataclasses import dataclass


@dataclass(frozen=True)
class NetworkInfo:
    ssid: str
    bssid: str
    channel: int | None = None
    signal: int | None = None
    security: str = "Unknown"


@dataclass(frozen=True)
class OperationResult:
    success: bool
    message: str
    output_path: str | None = None
