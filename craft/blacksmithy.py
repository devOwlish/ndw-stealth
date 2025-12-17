from py_stealth import *
from helpers.general import (
    log,
    cancel_targets,
    hungry,
)
from helpers.types import INGOT, SMITHS_HAMMER, FORGE
from helpers.colors import COPPER
from helpers.gumps import wait_for_gump
from helpers.items import stack_on_ground, ensure_equipped
from datetime import datetime as dt

TO_CRAFT: int = 0x1415
COLOR: int = COPPER

# 0x1412 -> Plate Helm 72 - 80
# 0x1411 -> Plate Legs 80 - 90
# 0x1415 -> Plate Chest 90 - ...


def craft_item(gump_button: int, resource: int, color: int) -> bool:
    if not FindTypeEx(resource, color, Ground(), False):
        log(f"No {hex(color)} {hex(resource)} on the ground to craft")
        return False

    started = GetNow()
    WaitTargetObject(FindItem())
    UseObject(ObjAtLayer(RhandLayer()))
    wait_for_gump(Self(), gump_button)
    WaitJournalLine(
        started, "You create|You destroy|You failed|You make", 10 * 2000)

    return True


def item_report():
    if FindTypeEx(INGOT, COLOR, Ground()):
        log(f"{GetTooltip(FindItem())} left on the ground")


if __name__ == "__main__":
    log(GetSkillCurrentValue("Blacksmithy"))
    log(f"Crafting {hex(TO_CRAFT)}")
    if not FindType(FORGE, Ground()):
        log("No forge found on the ground")
        exit(1)

    forge = FindItem()

    while not Dead():
        if not FindTypeEx(INGOT, COLOR, Ground()):
            log("No more ingots left")
            exit(1)

        ensure_equipped(SMITHS_HAMMER, RhandLayer())
        cancel_targets()
        craft_item(TO_CRAFT, INGOT, COLOR)

        if FindType(TO_CRAFT, Backpack()) and FindCount() >= 10:
            hungry(1, Ground())

            while FindType(TO_CRAFT, Backpack()):
                started = GetNow()
                WaitTargetObject(FindItem())
                UseObject(forge)
                WaitJournalLine(
                    started, "You manage|You fail", 5 * 2000)

            stack_on_ground(INGOT, COLOR)
            item_report()

        Wait(100)
