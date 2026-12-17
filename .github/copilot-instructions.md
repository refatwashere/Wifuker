# Wifuker Repository Instructions

## Mandatory project tracking

After every implementation, documentation, configuration, test, packaging, cleanup, review, or repository task:

1. Update [CHANGELOG.md](../CHANGELOG.md) with completed work, validation status, and relevant commit or file context.
2. Update [ROADMAP.md](../ROADMAP.md) by marking completed tasks, adding newly discovered tasks, and keeping future work accurate.
3. Keep completed work in `CHANGELOG.md` and future or remaining work in `ROADMAP.md`.
4. Use the existing status legend and checkbox format.
5. Do not mark hardware, live-network, clean-machine, or cross-platform behavior complete without executable or explicit integration evidence.
6. Include safety and scope regressions when credential-cracking or deauthentication behavior is touched or proposed.

## Tracking workflow

At the end of each task:

- Summarize what changed.
- Record tests or validation commands actually run.
- Record verification limitations.
- Convert newly discovered work into roadmap items.
- Check off roadmap items that were genuinely completed.
- Correct changelog statements that become outdated.

## Project scope

Wifuker is a passive Wi-Fi inventory and authorized packet-capture application with optional local Aircrack-ng and Hashcat execution.

Continue to prohibit:

- Deauthentication transmission.
- Handshake forcing.
- Automatic credential or handshake preparation.
- Bundled or remotely distributed Aircrack-ng, Hashcat, or wordlist artifacts.
- Wordlist downloads or credential-cracking automation outside explicit user selection.
- Undisclosed capture upload or remote control.

Optional engine integration must:

- Require an existing authorized capture and wordlist.
- Require explicit user confirmation.
- Discover engines from local folders or PATH only.
- Use argument-list subprocess execution without shell mode.
- Never download or include engine binaries in Git.
