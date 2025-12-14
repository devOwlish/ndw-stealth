from py_stealth import *
from helpers.general import (
    log,
    disconnect,
    cancel_targets,
    move,
    handle_death,
    init,
    GLOBAL_DELAY
)
from helpers.items import drop_here
from helpers.types import KINDLING, DAGGER
from helpers.containers import put_into_bank
from datetime import datetime as dt

JOURNAL_TIMEOUT_MS = 1 * 60 * 1000
WEIGHT_MARGIN = 20


def harvest(tile: tuple[int, int, int, int]) -> bool:
    log(f"Harvesting tile at {tile}")

    started = dt.now()
    cancel_targets()

    UseType(DAGGER, 0xFFFF)
    if not WaitForTarget(GLOBAL_DELAY):
        log("Failed to get target for")
        return False

    WaitTargetTile(*tile)
    return WaitJournalLine(started, "You chip off", JOURNAL_TIMEOUT_MS)


def handle_overweight(x, y: int) -> bool:
    threshold = MaxWeight() - WEIGHT_MARGIN

    if Weight() < threshold:
        return True

    while Weight() >= threshold:
        log(f"Dropping excessive kindling: {Weight()}/{MaxWeight()}")
        FindTypeEx(KINDLING, 0x0000, Backpack())
        drop_here(FindItem(), quantity=10)

    log("Weight limit reached, heading to bank")
    if not move(x, y, 0):
        log("Failed to reach bank")
        return False

    return put_into_bank(KINDLING)


if __name__ == "__main__":
    init()

    while not Dead():
        while Weight() < MaxWeight() - WEIGHT_MARGIN:
            handle_death()

            move(2501, 567, 0)
            harvest((0x0CCD, 2500, 567, 0))
            Wait(3000)

        handle_overweight(2505, 560)
