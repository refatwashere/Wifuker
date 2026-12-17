# Wifuker

Wifuker is a desktop Wi-Fi inventory and passive packet-capture utility built with Python, PyQt6, and Scapy.

It is intended for authorized security assessments, wireless administration, and isolated lab environments. It passively discovers beacon and probe-response frames and captures packets associated with a selected BSSID. It does not transmit deauthentication frames, generate credential guesses, or invoke password-cracking engines.

## Features

- Cross-platform interface discovery.
- Passive Wi-Fi network discovery.
- SSID, BSSID, channel, signal, and security-type display.
- Passive capture for a selected BSSID.
- Branded startup splash, application icon, and dark network background.
- Read-only PTW sample-capture analysis with no cracking integration.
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
- The application does not include a wordlist or password-cracking workflow.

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
