from py_stealth import *
from helpers.general import (
    log,
    cancel_targets,
    hungry,
)
from helpers.types import LOGS
from helpers.craft import craft_item
from datetime import datetime as dt

TRASH: int = 0x674B56EC
TOOL: int = 0x10E5
TO_CRAFT: int = 0x0E81

# 0x0F64 -> Torch 20 - 40
# 0x13B3 -> Club 40 - 52
# 0x1B7A -> Wooden Shield 52 - 65
# 0x0E8A -> Quarter Staff 65 - 78
# 0x0E81 -> Shephed's Crook 78 - ...


def item_report():
    if FindType(LOGS, Ground()):
        log(f"{GetTooltip(FindItem())} left on the ground")


if __name__ == "__main__":
    log(f"Crafting {hex(TO_CRAFT)}")
    while not Dead():
        if not FindType(LOGS, Ground()):
            log("No more logs left")
            exit(1)

        now = dt.now()
        cancel_targets()
        craft_item(TOOL, TO_CRAFT, LOGS, 0x0000)

        if FindType(TO_CRAFT, Backpack()) and FindCount() >= 10:
            hungry(1, Ground())
            item_report()
            while FindType(TO_CRAFT, Backpack()):
                MoveItem(FindItem(), -1, TRASH, 0, 0, 0)
                Wait(100)

        Wait(100)
