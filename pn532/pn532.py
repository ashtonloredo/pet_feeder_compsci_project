import signal
from typing import Any

import board
import busio
from adafruit_pn532.i2c import PN532_I2C
from digitalio import DigitalInOut

running = True


def stop(signum: int, frame: Any) -> None:
    global running
    running = False


def install_sigint_handler() -> None:
    signal.signal(signal.SIGINT, stop)


def create_pn532(
    *,
    scl: Any = board.SCL,
    sda: Any = board.SDA,
    req_pin_board: Any = board.D24,
    debug: bool = True,
) -> PN532_I2C:
    i2c = busio.I2C(scl, sda)
    req_pin = DigitalInOut(req_pin_board)

    pn532 = PN532_I2C(i2c, debug=debug, req=req_pin)

    _, ver, rev, _ = pn532.firmware_version
    print(f"Found PN532 with firmware version {ver}.{rev}")
    pn532.SAM_configuration()
    return pn532


def chip_detected(
    pn532: PN532_I2C,
    last_uid: bytes | None,
    *,
    timeout: float = 0.5,
) -> tuple[bool, bytes | None]:
    uid = pn532.read_passive_target(timeout=timeout)
    detected = uid is not None and uid != last_uid
    if detected:
        print(f"UID ({len(uid)} bytes): {uid.hex(':')}")
    return detected, uid


def program(pn532: PN532_I2C | None = None) -> None:
    global running
    running = True
    install_sigint_handler()

    reader = pn532 if pn532 is not None else create_pn532()

    print("Waiting for a card... (stop with Ctrl+C)")
    last_uid = None

    while running:
        _, last_uid = chip_detected(reader, last_uid, timeout=0.5)

    print("\nStopped.")


if __name__ == "__main__":
    program()