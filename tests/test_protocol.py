import pytest

from mvave_tankg_ble.protocol import (
    preset_to_program,
    program_change_frame,
    program_to_bank_position,
)


def test_program_change_frame_preset_one():
    assert program_change_frame(0, 0) == bytes([0x80, 0x80, 0xC0, 0x00])


def test_program_change_frame_program_and_channel():
    assert program_change_frame(2, 3) == bytes([0x80, 0x80, 0xC3, 0x02])


def test_program_change_frame_masks_to_7_bits():
    assert program_change_frame(200, 0)[3] == 200 & 0x7F


def test_preset_to_program():
    assert preset_to_program(1) == 0
    assert preset_to_program(36) == 35


@pytest.mark.parametrize("preset", [0, 37, -1])
def test_preset_to_program_out_of_range(preset):
    with pytest.raises(ValueError):
        preset_to_program(preset)


def test_program_to_bank_position():
    # Confirmed against hardware: program 0 -> A1, program 27 -> D7.
    assert program_to_bank_position(0) == (1, "A")
    assert program_to_bank_position(27) == (7, "D")
