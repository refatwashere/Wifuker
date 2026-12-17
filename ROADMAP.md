# Roadmap and Task Tracker

> **Project:** Wifuker  
> **Status:** Foundation complete; integration and platform validation remain.

This document tracks work that may be performed in the future. Items are intentionally separate from completed work in [CHANGELOG.md](CHANGELOG.md).

## Priority Levels

| Priority | Meaning |
|:---:|---|
| P0 | Required for a reliable supported release. |
| P1 | Strongly recommended for usability or release quality. |
| P2 | Valuable enhancement after core workflows stabilize. |

## Status Labels

- ⏳ Not started
- 🔄 In progress
- 🧪 Ready for testing
- ✅ Complete
- ⛔ Blocked
- 🚫 Out of scope

---

## P0 — Release Readiness

- [x] **Integrate optional external engine controls** — Aircrack-ng and Hashcat launch from explicit local capture and wordlist selections.
- [x] **Verify splash and icon packaging** — The Windows bundle contains the icon, splash, QSS, background, and sample resources.
- [ ] **Verify background scaling** — Test the 1344×756 backdrop at small, standard, and large window sizes in the packaged executable.
- [ ] **Add in-window branding header** — Show the icon and project label consistently above operational controls.
- [x] **Add sample fixture checks to CI** — Confirm `ptw.cap` remains readable and stable through automated tests.

- [ ] **Verify passive discovery on Windows** — `Wi-Fi` is now friendly; live capture requires Npcap and compatible WLAN hardware.
- [ ] **Verify passive discovery on Linux** — Test with local and monitor-capable interfaces.
- [ ] **Verify passive capture on Windows** — Confirm PCAP creation and frame matching.
- [ ] **Verify passive capture on Linux** — Confirm Scapy interface and privilege behavior.
- [x] **Add capture directory configuration** — Use OS application-data or user-data locations instead of the working directory.
- [ ] **Improve privilege detection** — Detect root, administrator, Npcap, and packet-capture capability before operations.
- [x] **Improve interface identification** — Windows WLAN adapters now display friendly names such as `Wi-Fi` and resolve to Scapy NPF identifiers; virtual, loopback, and Ethernet entries are excluded.
- [ ] **Add Scapy availability diagnostics** — Show dependency and capture-backend errors clearly.
- [x] **Fix packaged splash startup crash** — Startup exceptions are captured and Scapy discovery failures no longer escape constructor initialization.
- [ ] **Fix live worker cancellation behavior** — Verify stop events, thread teardown, and interface cleanup under long captures.
- [ ] **Improve capture validation** — Reject empty, corrupt, and unwritable captures before reporting success.
- [ ] **Add end-to-end GUI test coverage** — Cover startup, interface selection, scan, stop, selection, and capture.
- [ ] **Test clean virtual environments** — Verify installation and launch from a fresh environment.
- [ ] **Test Windows packaging** — Verify the initial Windows package on a clean Windows machine and with Npcap installed.
- [ ] **Test local Aircrack-ng execution** — Use an operator-provided authorized capture and licensed local wordlist.
- [ ] **Test local Hashcat execution** — Use an operator-provided compatible capture and licensed local wordlist.
- [x] **Package local engines without Git inclusion** — Build configuration includes `engines/` while `.gitignore` excludes engine and wordlist artifacts.
- [ ] **Test Linux packaging** — Produce and launch a PyInstaller package on a clean supported Linux distribution.
- [ ] **Publish a first release** — Tag a stable release with assets and platform prerequisites.

---

## P1 — Robustness and Usability

- [ ] **Add structured application logging** — Separate GUI logs from persistent files.
- [ ] **Add configuration persistence** — Save interface preference, timeout defaults, and output location.
- [ ] **Add data-export controls** — Export network inventory and capture metadata safely.
- [ ] **Add packet-count indicators** — Show capture progress without exposing packet payloads.
- [ ] **Add signal-strength normalization** — Present consistent signal units across operating systems.
- [ ] **Improve security labeling** — Detect and label Open, WPA, WPA2, WPA3, enterprise, and hidden networks accurately.
- [ ] **Add channel and band information** — Report 2.4 GHz, 5 GHz, and 6 GHz channel metadata when available.
- [ ] **Add scan duration presets** — Provide quick timeout choices while retaining custom values.
- [ ] **Add sorting and filtering** — Sort and filter network inventory by SSID, BSSID, channel, signal, or security.
- [ ] **Add a network details panel** — Show selected BSSID metadata without unnecessary packet data.
- [ ] **Add capture name customization** — Let authorized users name and organize captures.
- [ ] **Add secure capture deletion** — Provide confirmation and safe deletion for generated local captures.
- [ ] **Improve offline behavior** — Communicate unavailable interface backends without crashing.
- [ ] **Improve accessibility** — Review keyboard navigation, labels, contrast, and screen-reader behavior.
- [ ] **Add application settings** — Provide clear preferences for themes, directories, and timeouts.

---

## P2 — Engineering Enhancements

- [ ] **Separate UI themes** — Add supported light and dark themes consistent with the existing Qt design.
- [ ] **Use a model/view implementation** — Replace direct table mutation with a Qt table model for larger inventories.
- [ ] **Add typed platform adapters** — Create explicit Linux, Windows, and virtual-interface service implementations.
- [ ] **Add dependency injection** — Make Scapy and capture backends replaceable in tests.
- [ ] **Add integration fixtures** — Provide replayable PCAP fixtures for GUI and parser tests.
- [ ] **Add code-quality automation** — Run linting, formatting, and static analysis in CI.
- [ ] **Add multi-platform CI** — Test Windows and Linux jobs separately.
- [ ] **Add architecture documentation** — Include service diagrams and worker lifecycle documentation.
- [ ] **Add localization** — Extract UI strings and support translations.
- [ ] **Add import/export for inventory** — Support JSON or CSV export when useful to administrators.
- [ ] **Add update notifications** — Provide opt-in release notifications without auto-installation.
- [ ] **Create documentation website** — Publish an accessible guide with installation and troubleshooting pages.

---

## Testing Backlog

### Unit Tests

- [ ] Interface-name validation.
- [ ] SSID sanitization and hidden-network display.
- [ ] Network deduplicated updates.
- [ ] Security-label parsing.
- [ ] Channel parsing.
- [ ] Signal parsing.
- [ ] Capture file path validation.
- [ ] Capture result parsing.
- [ ] Worker stop-event behavior.

### Integration Tests

- [ ] Scapy interface discovery on Linux.
- [ ] Scapy interface discovery on Windows.
- [ ] Beacon scanning against a controlled access point.
- [ ] Probe-response scanning against a controlled access point.
- [ ] Passive capture creation and replay.
- [ ] Empty scan timeout handling.
- [ ] Empty capture timeout handling.
- [ ] Privilege failure handling.
- [ ] Invalid interface handling.
- [ ] Capture write-failure handling.

### GUI Tests

- [ ] Window startup.
- [ ] Interface refresh.
- [ ] Scan start and stop.
- [ ] Network table population.
- [ ] Network-row selection.
- [ ] Capture start and completion.
- [ ] Missing-interface warning.
- [ ] Missing-network warning.
- [ ] Window shutdown during active worker.

### Packaging Tests

- [ ] Windows executable on a clean machine.
- [ ] Linux executable on a clean machine.
- [ ] Missing Npcap diagnostic.
- [ ] Missing privilege diagnostic.
- [ ] Capture-directory permission failure.
- [ ] Resource and documentation inclusion.

---

## Documentation Backlog

- [ ] Add hardware compatibility guidance.
- [ ] Add Npcap installation and troubleshooting guidance.
- [ ] Add Linux distribution and interface setup guidance.
- [ ] Add a legal and authorized-use page.
- [ ] Add capture privacy and retention guidance.
- [ ] Add release and contribution procedures.
- [ ] Add support and issue-reporting guidance.
- [ ] Add screenshots and interface previews.
- [ ] Add a glossary for Wi-Fi, BSSID, SSID, PCAP, and monitor mode.

---

## Intentionally Excluded Features

The following features are excluded unless the project's scope is formally redesigned and reviewed:

- [ ] Deauthentication frame transmission.
- [ ] Automatic handshake forcing.
- [ ] WPA/WPA2 password guessing.
- [ ] Aircrack-ng or Hashcat integration.
- [ ] Wordlist distribution.
- [ ] Automated credential testing.
- [ ] Mass-target scanning behavior.
- [ ] Anonymous capture upload or cloud storage.
- [ ] Remote device control.

These exclusions are deliberate safety and scope decisions.

---

## Suggested Milestones

### Foundation

- [ ] Complete live platform integration.
- [ ] Complete privilege and interface diagnostics.
- [ ] Complete stable capture lifecycle handling.

### Public Beta

- [ ] Complete Windows and Linux clean-machine packaging tests.
- [ ] Complete integration test fixtures.
- [ ] Publish screenshots and installation documentation.

### Stable Release

- [ ] Complete P0 tasks.
- [ ] Complete user-facing privacy and authorization documentation.
- [ ] Tag the first stable release.
- [ ] Publish release assets and checksums.

### Maintenance

- [ ] Monitor issue reports.
- [ ] Review dependencies.
- [ ] Maintain platform compatibility.
- [ ] Preserve the passive, authorized-use scope.

---

## Links

- [README](README.md)
- [Changelog](CHANGELOG.md)
- [Master Documentation](Wifuker%20Master%20Documentation.md)
- [GitHub Repository](https://github.com/refatwashere/Wifuker)
