"""Bluetooth identifiers and preset model for the M-Vave Tank-G."""

# Standard Apple BLE-MIDI service exposed by the Tank-G.
MIDI_SERVICE_UUID = "03b80e5a-ede8-4b33-a751-6ce34ec4c700"
MIDI_IO_CHAR_UUID = "7772e5db-3868-4112-a1a9-f2669d106bf3"

# Proprietary M-Vave (Cuvave) service observed on the device. Used by the
# official app for configuration (LED colour, etc.); not reverse-engineered yet.
VENDOR_SERVICE_UUID = "0000ae40-0000-1000-8000-00805f9b34fb"
VENDOR_WRITE_CHAR_UUID = "0000ae41-0000-1000-8000-00805f9b34fb"
VENDOR_NOTIFY_CHAR_UUID = "0000ae42-0000-1000-8000-00805f9b34fb"

# Advertised BLE name prefix used for discovery filtering (e.g. "TANK-Gv2_BLE").
DEVICE_NAME_PREFIX = "TANK-G"

# Preset model: 36 presets (A1-D9), switched via MIDI Program Change on channel 0.
MIDI_CHANNEL = 0
PRESET_MIN = 1
PRESET_COUNT = 36
