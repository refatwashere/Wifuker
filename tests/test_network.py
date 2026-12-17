import pytest

from wifuker.services.network import normalize_bssid


def test_normalize_bssid_accepts_valid_address():
    assert normalize_bssid(" AA:BB:CC:DD:EE:FF ") == "aa:bb:cc:dd:ee:ff"


@pytest.mark.parametrize("value", ["", "aa:bb", "gg:bb:cc:dd:ee:ff", "not-a-bssid"])
def test_normalize_bssid_rejects_invalid_address(value):
    with pytest.raises(ValueError):
        normalize_bssid(value)
