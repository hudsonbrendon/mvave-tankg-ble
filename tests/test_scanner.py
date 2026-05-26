from unittest.mock import AsyncMock, patch

from mvave_tankg_ble.const import MIDI_SERVICE_UUID
from mvave_tankg_ble.scanner import discover


class _Dev:
    def __init__(self, address, name):
        self.address = address
        self.name = name


class _Adv:
    def __init__(self, local_name=None, service_uuids=None):
        self.local_name = local_name
        self.service_uuids = service_uuids or []


async def _run(discovered):
    with patch(
        "mvave_tankg_ble.scanner.BleakScanner.discover",
        new=AsyncMock(return_value=discovered),
    ):
        return await discover(timeout=0.1)


async def test_discover_matches_by_name():
    discovered = {"a": (_Dev("AA", "TANK-Gv2_BLE"), _Adv(local_name="TANK-Gv2_BLE"))}
    found = await _run(discovered)
    assert [d.address for d in found] == ["AA"]


async def test_discover_matches_by_service_uuid_without_name():
    discovered = {"b": (_Dev("BB", None), _Adv(service_uuids=[MIDI_SERVICE_UUID]))}
    found = await _run(discovered)
    assert [d.address for d in found] == ["BB"]


async def test_discover_ignores_other_devices():
    discovered = {"c": (_Dev("CC", "SomeLight"), _Adv(local_name="SomeLight"))}
    found = await _run(discovered)
    assert found == []
