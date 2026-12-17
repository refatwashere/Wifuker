# Sample Packet Files

This directory contains non-destructive fixture files for local analysis and testing.

## Files

| File | Format | Purpose |
|---|---|---|
| `ptw.cap` | PCAP-compatible packet capture | Packet-count and Dot11/BSSID analysis fixture |
| `test.ivs` | Legacy Aircrack-ng IVS format | Legacy format fixture; not interpreted as a PCAP by the current application |

## Safe Use

The files are passive packet samples. Wifuker does not transmit their contents, force handshakes, perform deauthentication, or launch password-cracking engines.

Use sample files only when you are authorized to test the application with captured network data.

## Application Integration

The **Analyze PTW Sample** menu action reads `ptw.cap` through Scapy and reports:

- Packet count.
- Dot11 frame count.
- Unique BSSID count.
- Detected format class.

The `test.ivs` file is retained as an organization and format fixture, but the current implementation does not claim full IVS parsing support.

## Test Data Handling

- Do not add captures containing unrelated private traffic.
- Redact or recreate fixtures containing sensitive network identifiers.
- Remove samples if provenance or redistribution rights are uncertain.
