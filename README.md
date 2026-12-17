# Wifuker

Wifuker is a desktop Wi-Fi inventory and passive packet-capture utility built with Python, PyQt6, and Scapy.

It is intended for authorized security assessments, wireless administration, and isolated lab environments. It passively discovers beacon and probe-response frames and captures packets associated with a selected BSSID. It does not transmit deauthentication frames or force handshakes. Optional offline use of locally installed Aircrack-ng or Hashcat requires an authorized capture, a wordlist, and explicit confirmation.

## Features

- Cross-platform interface discovery.
- Passive Wi-Fi network discovery.
- SSID, BSSID, channel, signal, and security-type display.
- Passive capture for a selected BSSID.
- Branded startup splash, application icon, and dark network background.
- Read-only PTW sample-capture analysis.
- Optional Aircrack-ng or Hashcat execution from local binaries or PATH.
- Background worker threads that keep the interface responsive.
- Structured capture results and application logging.
- Windows and Linux packaging scripts.
- Unit tests and continuous integration.

## Authorized Use

Use Wifuker only on networks and devices you own or are explicitly authorized to assess. Obtain permission before capturing wireless traffic. Follow all applicable laws, organizational policies, and radio-frequency regulations.

Monitor mode, packet capture, and interface access may require elevated privileges. The availability of passive scanning depends on the adapter, driver, operating system, and capture backend.

## Requirements

- Python 3.10 or newer.
- PyQt6.
- Scapy.
- A Wi-Fi adapter or capture interface supported by the operating system.
- Administrator, root, or equivalent capture privileges when required.

Npcap may be required on Windows for Scapy packet capture. Linux installations vary; use your distribution's supported Wi-Fi and packet-capture tools.

## Installation

### Windows

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m wifuker.main
```

### Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m wifuker.main
```

The compatibility launcher is also available:

```bash
python wifuker_gui.py
```

## Usage

1. Launch Wifuker.
2. Select a network interface.
3. Set the scan timeout and start a passive scan.
4. Select a discovered network.
5. Set the capture timeout and capture passive packets for the selected BSSID.
6. Review the generated `.pcap` file in the operating-system application-data `captures/` directory.

A packet capture can contain sensitive metadata or traffic. Store captures securely and delete them when they are no longer needed.

## Optional Aircrack-ng and Hashcat Usage

Wifuker can run locally installed Aircrack-ng or Hashcat against an existing authorized capture. It does not download engines or wordlists and does not send deauthentication traffic or force a handshake.

### Local Directory Layout

Place local tools here. These directories are intentionally ignored by Git:

```text
engines/
├── windows/
│   ├── aircrack-ng/
│   │   └── aircrack-ng.exe
│   └── hashcat/
│       ├── hashcat.exe
│       └── OpenCL/
└── linux/
    ├── aircrack-ng/
    │   └── aircrack-ng
    └── hashcat/
        └── hashcat
```

The app also discovers executables from the operating-system `PATH`. A local Windows executable may be placed directly in `engines/windows/`; a Linux executable may be placed directly in `engines/linux/`.

### Prepare a Capture

Use Wifuker for passive capture or provide an existing capture of an authorized network. Select the capture with **Browse Capture**. Select a licensed local wordlist with **Browse Wordlist**.

### Run an Engine

1. Place a valid capture and wordlist on the local machine.
2. Select the capture and wordlist in Wifuker.
3. Select Aircrack-ng or Hashcat.
4. Confirm that you have authorization.
5. Confirm the external-engine prompt.

Aircrack-ng is run with:

```text
aircrack-ng -w <wordlist> <capture>
```

Hashcat is run as a dictionary attack for the supported WPA/WPA2 capture mode:

```text
hashcat -m 22000 <capture> <wordlist> --status
```

Hashcat capture compatibility depends on the installed Hashcat version and the capture format. Convert or export only valid authorized captures before running Hashcat.

### Git and Distribution Rules

The following are excluded locally and from Git:

- `engines/`
- `aircrack-ng/`
- `hashcat/`
- `.exe` and engine archives.
- `wordlist.txt`, `*.dict`, and operator-provided wordlists.

PyInstaller packaging will include `engines/` only when that local directory exists. GitHub releases should not publish engines or wordlists unless their licenses and redistribution terms explicitly permit it.

### Safety Boundary

- Do not use packet injection or deauthentication with this project.
- Do not point the engine at an unauthorized network or capture.
- Do not distribute generated credentials or private captures.
- Treat any recovered credential as sensitive data.

## Project Structure

```text
wifuker/
├── main.py                 # Application entry point
├── main_window.py          # PyQt6 window and worker integration
├── models.py               # Application data types
├── capture.py              # Capture summary data
├── resources.py            # Source and bundle resource resolution
└── services/
    └── network.py          # Passive discovery and capture services
tests/
.github/workflows/ci.yml
resources/                 # Icons, splash, background, and Qt theme
Samples/                   # Passive packet fixture and format documentation
scripts/build_windows.py
scripts/build_linux.py
pyproject.toml
requirements.txt
LICENSE
README.md
Wifuker Master Documentation.md
```

## Development

Install development dependencies:

```bash
python -m pip install -r requirements.txt
```

Run tests:

```bash
python -m pytest
```

Check syntax:

```bash
python -m compileall -q wifuker tests wifuker_gui.py
```

## Packaging

### Windows

```powershell
python -m pip install -r requirements.txt
python scripts/build_windows.py
```

### Linux

```bash
python -m pip install pyinstaller
python scripts/build_linux.py
```

PyInstaller output is written to `dist/`. Packaging is not a substitute for testing the application on a clean system with a supported capture interface.

## Security and Privacy

- No shell commands are used for network operations.
- Interface and BSSID values are validated before packet operations.
- Passive captures remain in the local OS application-data `captures/` directory.
- Captures and logs can contain private information and should not be uploaded by default.
- The application does not include a wordlist or bundled password-cracking engine.
- Any local engine or wordlist must be supplied, licensed, and maintained by the operator.

## Contributing

Contributions should improve passive discovery, capture validation, cross-platform interface support, testing, accessibility, and documentation. Contributions that add indiscriminate deauthentication or credential-guessing behavior will not be accepted.

Before submitting changes:

1. Run the test suite.
2. Run the syntax check.
3. Test with a benign local or isolated lab adapter.
4. Document any privilege or platform requirements.

## Project History and Roadmap

- [View the complete changelog](CHANGELOG.md)
- [Review available visual and sample resources](resources/README.md)
- [View completed work and future tasks](ROADMAP.md)
- [Read the master project documentation](Wifuker%20Master%20Documentation.md)

## License

MIT License. See [LICENSE](LICENSE).
