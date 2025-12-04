from py_stealth import *
from helpers.general import (
    log,
    cancel_targets,
    GLOBAL_DELAY
)
from helpers.types import LOGS
from helpers.containers import withdraw_stackable_from_bank
from datetime import datetime as dt


def ensure_stackable_amount(type: int, quantity: int, color: int = 0xFFFF) -> bool:
    FindTypeEx(type, color, Backpack(), False)
    if FindFullQuantity() >= quantity:
        return True

    log(f"Not enough items in backpack: {FindFullQuantity()} < {quantity}")

    return withdraw_stackable_from_bank(type, quantity, color)


def find_gump(gump_id):
    for _gump in range(0, GetGumpsCount()):

        if GetGumpSerial(_gump) == gump_id:
            log("match")
            return True
    return False


def wait_for_gump(button):
    _try = 0
    while not find_gump(0x8222e6):
        _try += 1
        Wait(500)
        if _try > 30:
            print("wat_for_gump timeout")
            return

    WaitGump(button)


if __name__ == "__main__":
    # 3940 0x10E5 -> Torch
    # 5043 0x13B3 -> Club
    # 7034 0x1B7A -> Wooden Shield
    while True:
        if not ensure_stackable_amount(LOGS, 50):
            log("Failed to ensure logs in backpack")
            exit(1)

        now = dt.now()
        cancel_targets()
        WaitTargetType(LOGS)
        UseType(0x10E5, 0xFFFF)

        wait_for_gump(7034)
        WaitJournalLine(now, "You made|You create|You destroy", 15000)

        if FindType(0x1B7A, Backpack()) and FindCount() >= 10:
            while FindType(0x1B7A, Backpack()):
                MoveItem(FindItem(), -1, 0x7A930C11, 0, 0, 0)

        print("Done batch")
        Wait(1000)
