"""Pure builders for Tank-G BLE-MIDI frames. No I/O here."""

from __future__ import annotations

from .const import MIDI_CHANNEL, PRESET_COUNT, PRESET_MIN

_BLE_MIDI_HEADER = 0x80
_BLE_MIDI_TIMESTAMP = 0x80


def program_change_frame(program: int, channel: int = MIDI_CHANNEL) -> bytes:
    """Build a BLE-MIDI packet carrying a single Program Change message.

    ``program`` is a MIDI program number (0-127); ``channel`` is 0-15.
    Frame layout: ``[0x80, 0x80, 0xC0 | channel, program]``.
    """
    status = 0xC0 | (channel & 0x0F)
    return bytes([_BLE_MIDI_HEADER, _BLE_MIDI_TIMESTAMP, status, program & 0x7F])


def preset_to_program(preset: int) -> int:
    """Convert a UI preset number (1-36) to a 0-indexed MIDI program (0-35)."""
    if not PRESET_MIN <= preset <= PRESET_COUNT:
        raise ValueError(f"preset must be {PRESET_MIN}-{PRESET_COUNT}, got {preset}")
    return preset - PRESET_MIN


def program_to_bank_position(program: int) -> tuple[int, str]:
    """Decode a 0-indexed program into the pedal's (bank, position) display.

    The Tank-G is bank-major with 4 positions per bank: bank = program // 4 + 1
    (1-9) and position = A/B/C/D. Example: program 27 -> (7, "D") == preset D7.
    """
    bank = program // 4 + 1
    position = "ABCD"[program % 4]
    return bank, position
