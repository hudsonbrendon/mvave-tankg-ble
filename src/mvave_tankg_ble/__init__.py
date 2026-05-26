"""mvave-tankg-ble: control an M-Vave Tank-G pedal over Bluetooth LE."""

from .device import TankG
from .protocol import preset_to_program, program_change_frame, program_to_bank_position
from .scanner import discover

__version__ = "0.1.0"
__all__ = [
    "TankG",
    "discover",
    "preset_to_program",
    "program_change_frame",
    "program_to_bank_position",
]
