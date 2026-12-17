# Changelog

> **Project:** Wifuker  
> **Repository:** [github.com/refatwashere/Wifuker](https://github.com/refatwashere/Wifuker)  
> **License:** MIT

All notable work completed for Wifuker is documented here. Future work is tracked separately in [ROADMAP.md](ROADMAP.md).

## Status Legend

- ✅ Completed and verified
- 🧪 Automated or local validation completed
- ⚠️ Implemented but requiring hardware, platform, or live integration verification
- ⏳ Planned
- 🚫 Intentionally excluded

---

## Windows Application Build

| Status | Change |
|:---:|---|
| ✅ | Added PyInstaller to `requirements.txt` for reproducible Windows builds. |
| ✅ | Installed PyInstaller in the project virtual environment. |
| ✅ | Updated `scripts/build_windows.py` to resolve PyInstaller from virtual-environment or PATH locations. |
| ✅ | Added explicit `.ico`, clean-build, and non-interactive PyInstaller arguments. |
| ✅ | Built a Windows executable bundle at `dist/Wifuker/Wifuker.exe`. |
| ✅ | Verified the executable size: 6,890,631 bytes. |
| ✅ | Recorded executable SHA-256: `2AED0B8DA841B91907213091AB594145B0ABDF61251AFF801000B4C9D130BAD7`. |
| ✅ | Verified resources and Samples in `dist/Wifuker/_internal/resources/` and `dist/Wifuker/_internal/Samples/`. |
| ✅ | Launched the packaged executable and confirmed a Wifuker process remained active. |
| 🧪 | Re-ran 9 unit tests and Python compilation successfully after the build-script change. |
| ⚠️ | Live Windows packet capture remains unverified because Npcap/libpcap is unavailable in the build environment. |
| ⚠️ | Clean-machine and long-session packaging validation remains pending. |

---

## WLAN Interface Selection

| Status | Change |
|:---:|---|
| ✅ | Replaced raw Windows NPF GUIDs with friendly WLAN adapter names. |
| ✅ | Verified the Windows selector shows `Wi-Fi` instead of device GUID strings. |
| ✅ | Added mapping from friendly `Wi-Fi` name to Scapy NPF device identifier. |
| ✅ | Filtered virtual, hosted, filter-driver, QoS, and Wi-Fi Direct entries. |
| ✅ | Added a Refresh control for adapter rediscovery. |
| ✅ | Added the `WLAN Interface` label and fallback `No WLAN interface found`. |
| ✅ | Fixed the Qt background aspect-ratio enum that prevented repeated window painting. |
| ✅ | Verified the final packaged executable remains running without a startup log. |
| 🧪 | Added interface mapping tests; 16 project tests pass. |
| ⚠️ | Live monitor-mode and 802.11 capture support still requires Npcap and a compatible adapter. |

---

## Packaged Startup Crash Fix

| Status | Change |
|:---:|---|
| ✅ | Added startup exception logging for packaged application failures. |
| ✅ | Protected Scapy interface discovery with an exception fallback. |
| ✅ | Added constructor fallback so missing capture backends return an empty interface list instead of crashing. |
| ✅ | Rebuilt and launched the Windows executable after splash startup. |
| ✅ | Verified the rebuilt executable remained running after the splash and main window appeared. |
| ✅ | Verified no startup exception log was created after successful launch. |
| ✅ | Rebuilt executable size: 6,897,271 bytes. |
| ✅ | Recorded rebuilt executable SHA-256: `9CAE6281A7283BB2C35B0994E7682B70F5CA290ED49E833BE1EE3E5490073074`. |
| ⚠️ | Visual confirmation of the live window still depends on the interactive desktop session. |

---

## Optional External Engine Integration

| Status | Change |
|:---:|---|
| ✅ | Added optional local Aircrack-ng and Hashcat discovery from PATH or `engines/windows|linux`. |
| ✅ | Added shell-free argument-list execution for engine processes. |
| ✅ | Added capture and wordlist file selectors to the PyQt interface. |
| ✅ | Added explicit authorization checkbox and confirmation dialog before engine start. |
| ✅ | Added Aircrack-ng command construction using `-w <wordlist> <capture>`. |
| ✅ | Added Hashcat command construction using mode `22000`, capture, wordlist, and `--status`. |
| ✅ | Added `engines/`, engine folders, executables, archives, and wordlist patterns to Git exclusions. |
| ✅ | Added Windows and Linux build inclusion for optional local engine directories. |
| ✅ | Updated repository instructions, README, master documentation, and safety scope. |
| 🧪 | Added engine unit tests; 14 project tests pass overall. |
| ✅ | Rebuilt the Windows executable after engine integration; size is 6,896,121 bytes. |
| ✅ | Recorded rebuilt executable SHA-256: `BF1B4F288FCF172FF97FDA5C070EDF65C6FBF32A8B8E268232766B6B4E35F639`. |
| ✅ | Verified the packaged app launches and Git ignores all engine and wordlist locations. |
| ⚠️ | Live engine execution remains unverified because no local binaries or operator-provided wordlist are present. |
| ⚠️ | No engine binary or wordlist was committed or added to GitHub. |

---

## Documentation and Project Tracking

| Status | Change |
|:---:|---|
| ✅ | Added `.github/copilot-instructions.md` so future repository tasks keep the changelog and roadmap synchronized. |
| ✅ | Recorded the visual-resource integration, sample fixture support, and project refinement in this changelog. |
| ✅ | Recorded completed and remaining visual, packaging, testing, and platform work in the roadmap. |

---

## Visual and Resource Integration

| Status | Change |
|:---:|---|
| ✅ | Integrated `resources/icon.png` and `resources/icon.ico` for application identity. |
| ✅ | Added `resources/splash.png` startup splash handling. |
| ✅ | Added `resources/background.jpeg` as a subtle main-window backdrop. |
| ✅ | Applied `resources/style.qss` for the dark operational interface. |
| ✅ | Added a resource resolver supporting source and PyInstaller bundle layouts. |
| ✅ | Added a safe PTW sample-capture analysis action. |
| ✅ | Added resource and sample provenance notes. |
| ✅ | Included visual and sample resources in Windows and Linux PyInstaller builds. |
| ✅ | Moved capture output from the working directory to the operating-system application-data directory. |
| 🧪 | Headlessly verified GUI startup and loading of the 1344×756 main-window background. |
| 🧪 | Added PTW sample-fixture tests; 9 tests pass in the local test suite. |
| ✅ | Published the visual and project refinement as commit `bf6193e`. |

---

## Project Reconstruction

### Project Direction

| Status | Change |
|:---:|---|
| ✅ | Consolidated the original CLI, GUI, bundling, and architecture notes into [Wifuker Master Documentation.md](Wifuker%20Master%20Documentation.md). |
| ✅ | Replaced the conflicting prototype direction with a cross-platform authorized Wi-Fi inventory and passive capture scope. |
| ✅ | Removed deauthentication, handshake-forcing, credential guessing, and password-cracking functionality from the rebuilt project. |
| ✅ | Documented that the project is for owned or explicitly authorized networks and isolated lab environments. |
| 🚫 | Did not preserve or promote the original large unlicensed/unverified password-list artifact. |

### Repository Structure

| Status | Change |
|:---:|---|
| ✅ | Created a Python package under `wifuker/`. |
| ✅ | Added `wifuker/main.py` as the application entry point. |
| ✅ | Added `wifuker/main_window.py` for PyQt6 UI and worker-thread integration. |
| ✅ | Added `wifuker/models.py` for typed application data. |
| ✅ | Added `wifuker/services/network.py` for interface discovery, passive discovery, and capture. |
| ✅ | Added `wifuker/services/__init__.py` for service exports. |
| ✅ | Added a compatibility entry point at `wifuker_gui.py`. |
| ✅ | Added a `tests/` package with initial unit coverage. |
| ✅ | Added a `scripts/` directory for Linux and Windows build entry points. |
| ✅ | Added `.github/workflows/ci.yml` for automated testing. |
| ✅ | Added GitHub issue and pull-request templates. |

---

## Application Changes

### Data and Models

| Status | Change |
|:---:|---|
| ✅ | Added immutable `NetworkInfo` records containing SSID, BSSID, channel, signal, and security metadata. |
| ✅ | Added immutable `OperationResult` records containing success state, messages, and optional output paths. |
| ✅ | Added BSSID validation and normalization using a strict hexadecimal MAC-address pattern. |

### Interface Discovery

| Status | Change |
|:---:|---|
| ✅ | Added Scapy-based interface discovery. |
| ✅ | Added interface selection to the desktop UI. |
| ✅ | Added a fallback state for environments without detected interfaces. |

### Passive Network Discovery

| Status | Change |
|:---:|---|
| ✅ | Added beacon and probe-response frame scanning. |
| ✅ | Added SSID, BSSID, channel, signal, and security extraction. |
| ✅ | Added BSSID deduplicated network discovery. |
| ✅ | Added hidden-network display as `<hidden>`. |
| ✅ | Added timeout and thread-safe stop-event support. |
| ✅ | Added incremental network updates to the GUI table. |

### Passive Packet Capture

| Status | Change |
|:---:|---|
| ✅ | Added capture selection by validated BSSID. |
| ✅ | Added timeout-based passive packet collection. |
| ✅ | Added matching for BSSID fields in captured frames. |
| ✅ | Added PCAP output under `captures/`. |
| ✅ | Added an operation result with capture count and output path. |
| ✅ | Removed all frame transmission and deauthentication behavior. |

### PyQt6 Interface

| Status | Change |
|:---:|---|
| ✅ | Added a main window with interface, scan-duration, and capture-duration controls. |
| ✅ | Added scan, stop, and capture-selected actions. |
| ✅ | Added a five-column network table. |
| ✅ | Added a progress bar and timestamped application log. |
| ✅ | Added background `QThread` workers for scanning and capture operations. |
| ✅ | Added Qt signals for status, progress, network discovery, and completion. |
| ✅ | Added worker shutdown handling for window closure. |
| ✅ | Added warning dialogs for missing interfaces and unselected networks. |

### Safety and Process Handling

| Status | Change |
|:---:|---|
| ✅ | Removed shell-command execution from network and capture operations. |
| ✅ | Added strict BSSID validation before capture. |
| ✅ | Added thread cancellation through `threading.Event`. |
| ✅ | Added local capture-path management. |
| ✅ | Documented the requirement for lawful, owned, or authorized testing. |

---

## Build and Distribution

| Status | Change |
|:---:|---|
| ✅ | Added `requirements.txt` with PyQt6, Scapy, and pytest constraints. |
| ✅ | Added `pyproject.toml` with package discovery and pytest configuration. |
| ✅ | Added a console script entry point named `wifuker`. |
| ✅ | Added a Windows PyInstaller build script. |
| ✅ | Added a Linux PyInstaller build script. |
| ✅ | Added `.gitignore` rules for virtual environments, captures, logs, secrets, archives, and vendored engine directories. |
| ✅ | Added MIT licensing through `LICENSE`. |
| ⚠️ | Packaging scripts exist but require clean-machine and platform-specific execution verification. |

---

## Documentation

| Status | Change |
|:---:|---|
| ✅ | Replaced conflicting project documentation with one master specification. |
| ✅ | Created a detailed installation and usage guide in `README.md`. |
| ✅ | Documented project structure, dependencies, security, privacy, testing, and contribution rules. |
| ✅ | Added this changelog. |
| ✅ | Added a dedicated future roadmap and task tracker. |
| ✅ | Added GitHub issue and pull-request templates. |

---

## Testing and Validation

| Status | Change |
|:---:|---|
| 🧪 | Installed runtime and test dependencies in the project virtual environment. |
| 🧪 | Added model and BSSID validation unit tests. |
| 🧪 | Ran pytest: **9 tests passed**, including the PTW sample-capture fixture. |
| 🧪 | Ran Python compilation for application and test sources successfully. |
| 🧪 | Verified Pylance syntax for core network and GUI modules. |
| 🧪 | Instantiated the PyQt main window headlessly. |
| ⚠️ | Live packet capture remains unverified on an authorized physical or virtual network interface. |
| ⚠️ | The environment reported no libpcap/Npcap provider during GUI smoke testing. |

---

## Repository and Publication

| Status | Change |
|:---:|---|
| ✅ | Initialized a Git repository in the workspace. |
| ✅ | Added the GitHub origin `https://github.com/refatwashere/Wifuker.git`. |
| ✅ | Created and pushed the initial `main` branch commit. |
| ✅ | Published commit `468681d — Build Wifuker passive Wi-Fi inventory application`. |
| ✅ | Verified the published branch tracking: `main` → `origin/main`. |

---

## Files Removed or Excluded

| Status | Change |
|:---:|---|
| ✅ | Removed the legacy root `Wifuker.py` prototype references from the active implementation. |
| ✅ | Removed installer references for nonexistent Linux and Windows installer scripts. |
| ✅ | Removed the original unproven `wordlist.txt` artifact. |
| ✅ | Excluded third-party engine archives and directories from the project baseline. |
| ✅ | Excluded generated captures, logs, virtual environments, archives, and executables. |

## Public GitHub

- [Repository](https://github.com/refatwashere/Wifuker)
- [README](README.md)
- [Master Documentation](Wifuker%20Master%20Documentation.md)
- [Roadmap](ROADMAP.md)
- [MIT License](LICENSE)
