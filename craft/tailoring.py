from py_stealth import *
from helpers.general import (
    log,
    cancel_targets,
    hungry,
)
from helpers.types import SEWING_KIT, CLOTH, SCISSORS
from helpers.craft import craft_item
from helpers.items import stack_on_ground
from datetime import datetime as dt

TRASH: int = 0x674B56EC
TO_CRAFT: int = 0x1EFF

# 0x1F7B -> Doublet 50 - 60
# 0x1F01 -> Plain Dress 60 - 70
# 0x1FFD -> Surcoat 70 - 80
# 0x1EFF -> Fancy Dress 80 - ...


def item_report():
    if FindType(CLOTH, Ground()):
        log(f"{GetTooltip(FindItem())} left on the ground")


if __name__ == "__main__":
    log(f"Crafting {hex(TO_CRAFT)}")
    while not Dead():
        if not FindType(CLOTH, Ground()):
            log("No more cloth left")
            exit(1)

        now = dt.now()
        cancel_targets()
        craft_item(SEWING_KIT, TO_CRAFT, CLOTH, 0x0000)

        if FindType(TO_CRAFT, Backpack()) and FindCount() >= 30:
            hungry(1, Ground())

            while FindType(TO_CRAFT, Backpack()):
                WaitTargetObject(FindItem())
                UseType(SCISSORS, 0xFFFF)
                Wait(500)

            stack_on_ground(CLOTH, 0x0000)
            item_report()

        Wait(100)
