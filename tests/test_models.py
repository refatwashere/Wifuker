from wifuker.models import NetworkInfo, OperationResult


def test_network_info_is_frozen():
    network = NetworkInfo("Lab", "aa:bb:cc:dd:ee:ff", 6, -42, "WPA2")
    assert network.ssid == "Lab"
    assert network.security == "WPA2"


def test_operation_result_fields():
    result = OperationResult(True, "Done", "capture.pcap")
    assert result.success
    assert result.output_path == "capture.pcap"
