"""Tiny CLI: scan for a Tank-G and switch presets."""

from __future__ import annotations

import argparse
import asyncio

from .device import TankG
from .scanner import discover


async def _scan(timeout: float) -> None:
    devices = await discover(timeout=timeout)
    if not devices:
        print("No Tank-G found.")
        return
    for device in devices:
        print(f"{device.address}  {device.name!r}")


async def _preset(address: str | None, preset: int, timeout: float) -> None:
    if address is None:
        devices = await discover(timeout=timeout)
        if not devices:
            print("No Tank-G found.")
            return
        address = devices[0].address
    async with TankG(address) as pedal:
        await pedal.set_preset(preset)
    print(f"Set preset {preset} on {address}.")


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="mvave-tankg", description="Control an M-Vave Tank-G over Bluetooth LE."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    scan = sub.add_parser("scan", help="scan for nearby Tank-G pedals")
    scan.add_argument("--timeout", type=float, default=5.0)

    preset = sub.add_parser("preset", help="switch to a preset (1-36)")
    preset.add_argument("number", type=int)
    preset.add_argument("--address", default=None, help="BLE address (skips scan)")
    preset.add_argument("--timeout", type=float, default=5.0)

    args = parser.parse_args()
    if args.command == "scan":
        asyncio.run(_scan(args.timeout))
    elif args.command == "preset":
        asyncio.run(_preset(args.address, args.number, args.timeout))


if __name__ == "__main__":
    main()
