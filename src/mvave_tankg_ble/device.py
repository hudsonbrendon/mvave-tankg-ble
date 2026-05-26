"""Async control of an M-Vave Tank-G over BLE using bleak."""

from __future__ import annotations

import logging

from bleak import BleakClient
from bleak.backends.device import BLEDevice

from .const import MIDI_CHANNEL, MIDI_IO_CHAR_UUID
from .protocol import preset_to_program, program_change_frame

_LOGGER = logging.getLogger(__name__)


class TankG:
    """A single M-Vave Tank-G pedal.

    Accepts either a bleak ``BLEDevice`` (preferred, e.g. from Home Assistant's
    shared scanner / Bluetooth proxies) or a string MAC/UUID address. Use it as
    an async context manager to connect and disconnect automatically::

        async with TankG(device) as pedal:
            await pedal.set_preset(12)
    """

    def __init__(self, device: BLEDevice | str) -> None:
        self._device = device
        self._client = BleakClient(device)

    @property
    def is_connected(self) -> bool:
        return self._client.is_connected

    async def connect(self) -> None:
        if not self._client.is_connected:
            _LOGGER.debug("Connecting to Tank-G %s", self._device)
            await self._client.connect()

    async def disconnect(self) -> None:
        if self._client.is_connected:
            _LOGGER.debug("Disconnecting from Tank-G %s", self._device)
            await self._client.disconnect()

    async def __aenter__(self) -> TankG:
        await self.connect()
        return self

    async def __aexit__(self, *_exc: object) -> None:
        await self.disconnect()

    async def send_program_change(
        self, program: int, channel: int = MIDI_CHANNEL
    ) -> None:
        """Send a raw MIDI Program Change (program 0-127, channel 0-15)."""
        await self.connect()
        frame = program_change_frame(program, channel)
        _LOGGER.debug("Writing %s to Tank-G %s", frame.hex(), self._device)
        # The BLE-MIDI characteristic is write-without-response.
        await self._client.write_gatt_char(MIDI_IO_CHAR_UUID, frame, response=False)

    async def set_preset(self, preset: int) -> None:
        """Switch to a UI preset (1-36)."""
        await self.send_program_change(preset_to_program(preset))
