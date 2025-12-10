from py_stealth import (
    GetGumpsCount,
    GetGumpSerial,
    Wait,
    WaitGump
)
from .general import log


def find_gump(gump_serial: int) -> bool:
    for gump in range(0, GetGumpsCount()):

        if GetGumpSerial(gump) == gump_serial:
            return True
    return False


def wait_for_gump(gump_serial: int, button: int) -> None:
    attempts = 0
    while not find_gump(gump_serial):
        attempts += 1
        Wait(500)
        if attempts > 30:
            log("wat_for_gump timeout")
            return

    WaitGump(button)
