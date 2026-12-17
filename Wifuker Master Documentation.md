# Wifuker Master Project Documentation

## Product Summary

Wifuker is an authorized Wi-Fi inventory and passive packet-capture desktop application for Windows and Linux. It discovers nearby networks, presents selected BSSID metadata, and saves passive packets associated with a selected network.

The project excludes deauthentication and handshake forcing. Optional credential testing is available only through explicit, local, authorized Aircrack-ng or Hashcat execution. Engines and wordlists are never downloaded or distributed by the repository.

## Visual and Resource Layer

The application uses the following resources:

- `resources/icon.png` and `resources/icon.ico` for application identity.
- `resources/splash.png` for startup presentation.
- `resources/background.jpeg` as a subdued operational window backdrop.
- `resources/style.qss` for widgets, tables, logs, controls, and the dark theme.
- `Samples/ptw.cap` for passive packet-summary analysis.
- `Samples/test.ivs` as a legacy format fixture without active IVS cracking support.

`wifuker/resources.py` resolves these paths from source execution and PyInstaller bundle execution. Linux and Windows build scripts include the `resources/` and `Samples/` directories.

## Architecture

The application is divided into:

- `wifuker/main.py`: PyQt application bootstrap.
- `wifuker/main_window.py`: GUI, user actions, worker threads, and signals.
- `wifuker/models.py`: immutable network and operation result types.
- `wifuker/services/network.py`: interface discovery, passive beacon discovery, and passive capture.
- `tests/`: unit tests for data types and input validation.
- `scripts/`: platform packaging entry points.
- `.github/workflows/ci.yml`: build and test automation.

The GUI must not manipulate Scapy objects or worker threads directly. It invokes service functions through `QThread` subclasses and receives typed or primitive signals.

## Data Model

### NetworkInfo

A `NetworkInfo` contains:

- SSID.
- BSSID.
- Optional channel.
- Optional signal level.
- A security label when detectable.

A hidden SSID is represented as `<hidden>` while retaining the BSSID.

### OperationResult

An `OperationResult` contains:

- A success flag.
- A user-readable message.
- An optional local output path.

## Passive Workflow

### Interface Discovery

The service obtains interfaces through Scapy. Interface names are passed to Scapy without shell expansion or string interpolation.

### Network Discovery

The scanner:

1. Sniffs for beacon and probe-response frames.
2. Extracts the SSID and BSSID.
3. Extracts channel and signal metadata when available.
4. Deduplicates networks by BSSID.
5. Emits each newly discovered network through a callback.
6. Stops after the configured timeout or stop event.

The scan does not transmit frames.

### Passive Capture

The capture service:

1. Validates the selected interface.
2. Validates the BSSID format.
3. Captures frames whose address fields match the BSSID.
4. Stops after the timeout or stop event.
5. Writes packets to `captures/` as a local PCAP file.
6. Returns a structured result.

The capture does not inject or deauthenticate traffic.

## GUI Requirements

The main window contains:

- Interface selector.
- Scan timeout.
- Capture timeout.
- Scan and stop controls.
- Capturing control.
- Network table.
- Progress indicator.
- Timestamped application log.

Only one long-running worker should be active at a time. The stop control sets a thread-safe event. The window waits briefly for an active worker during shutdown.

## Error Handling

The application distinguishes:

- No interfaces detected.
- Missing adapter privileges.
- Invalid BSSID input.
- Scan timeout or cancellation.
- Capture timeout or no matching packets.
- Invalid or unwritable output path.
- Scapy or operating-system capture failure.

Each error should reach the GUI through a log or typed result, not an uncaught background-thread exception.

## Security and Privacy

- Use only on authorized networks.
- Never upload captures automatically.
- Store captures locally and securely.
- Do not log unrelated sensitive payload contents.
- Use argument-safe, shell-free service APIs.
- Validate all file and network identifiers.
- Apply least-privilege privileges only when packet capture requires them.

## Packaging

PyInstaller may bundle the Python runtime and application dependencies. The packaged application must:

- Include PyQt6 and Scapy runtime dependencies.
- Be tested on a clean supported operating system.
- Create captures in a writable application or user data location.
- Respect operating-system privilege prompts.
- Avoid requiring the source virtual environment.

## Optional Local Engine Integration

Wifuker discovers optional engines through:

- `engines/windows/aircrack-ng/aircrack-ng.exe`.
- `engines/windows/hashcat/hashcat.exe`.
- `engines/linux/aircrack-ng/aircrack-ng`.
- `engines/linux/hashcat/hashcat`.
- The operating-system `PATH`.

The GUI requires:

- An existing capture file.
- An existing local wordlist.
- An explicit authorization checkbox.
- A confirmation dialog before process start.

Aircrack-ng receives capture and wordlist paths as separate subprocess arguments. Hashcat receives mode `22000`, the capture, the wordlist, and status mode. Commands use argument lists and never enable shell interpretation.

The engine directories, executables, archives, and wordlists are excluded through `.gitignore` and must not be committed or redistributed without appropriate licenses.

The integration does not download engines, download wordlists, transmit frames, force handshakes, or enable deauthentication.

## Testing

Tests cover:

- Network model construction.
- Operation result construction.
- Valid BSSID normalization.
- Invalid BSSID rejection.

Integration testing should use an isolated, locally controlled wireless network or virtual capture interface. Packaging tests should launch on clean Linux and Windows systems.

## Implementation Status

The current project provides:

- Functional passive network discovery.
- A PyQt6 desktop interface.
- Passive packet capture for a selected BSSID.
- Structured unit tests.
- Packaging entry points.
- Continuous-integration configuration.
- Public repository documentation.

It is not a deauthentication or automated penetration-testing framework. Credential-testing operations require explicit capture and wordlist selection, authorization confirmation, and local third-party engines.
