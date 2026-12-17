import pytest

from wifuker.services.network import list_interfaces, normalize_bssid


def test_list_interfaces_returns_empty_when_scapy_fails(monkeypatch):
    monkeypatch.setattr("wifuker.services.network._windows_wlan_interfaces", lambda: [])
    monkeypatch.setattr(
        "wifuker.services.network.get_if_list",
        lambda: (_ for _ in ()).throw(RuntimeError("capture backend unavailable")),
    )
    assert list_interfaces() == []


def test_resolve_interface_maps_friendly_name(monkeypatch):
    class Interface:
        name = "Wi-Fi"
        description = "Wireless Adapter"
        network_name = r"\Device\NPF_{TEST}"

    class Interfaces:
        def values(self):
            return [Interface()]

    monkeypatch.setattr("wifuker.services.network.conf.ifaces", Interfaces())
    from wifuker.services.network import resolve_interface

    assert resolve_interface("Wi-Fi") == r"\Device\NPF_{TEST}"


def test_normalize_bssid_accepts_valid_address():
    assert normalize_bssid(" AA:BB:CC:DD:EE:FF ") == "aa:bb:cc:dd:ee:ff"


@pytest.mark.parametrize("value", ["", "aa:bb", "gg:bb:cc:dd:ee:ff", "not-a-bssid"])
def test_normalize_bssid_rejects_invalid_address(value):
    with pytest.raises(ValueError):
        normalize_bssid(value)
