from py_stealth import *
from helpers.general import (
    log,
    cancel_targets,
    hungry,
)
from helpers.types import INGOT, SMITHS_HAMMER, FORGE
from helpers.colors import COPPER
from helpers.gumps import wait_for_gump
from helpers.craft import ensure_tools
from helpers.items import stack_on_ground, ensure_equipped
from datetime import datetime as dt


def get_craft_item() -> dict:
    skill = GetSkillCurrentValue("Blacksmithy")
    item = {}

    log(f"Current Blacksmithy skill: {skill}")
    rules = [
        (25, {"item": 0x0F51, "color": COPPER, "name": "Dagger"}),
        (36, {"item": 0x0F5C, "color": COPPER, "name": "Mace"}),
        (45, {"item": 0x1440, "color": COPPER, "name": "Cutlass"}),
        (51, {"item": 0x13B5, "color": COPPER, "name": "Scimtar"}),
        (56, {"item": 0x1401, "color": COPPER, "name": "Kryss"}),
        (65, {"item": 0x13FE, "color": COPPER, "name": "Katana"}),
        (75, {"item": 0x1402, "color": COPPER, "name": "Short spear"}),
        (85, {"item": 0x1412, "color": COPPER, "name": "Plate helm"}),
        (95, {"item": 0x1411, "color": COPPER, "name": "Plate legs"}),
        (110, {"item": 0x1415, "color": COPPER, "name": "Plate chest"}),
    ]

    for upper, result in rules:
        if skill < upper:
            item = result
            break

    if not item:
        log("Skill limit reached")
        exit(1)

    log(f"Crafting: {item['name']}, color: {hex(item['color'])}")

    return item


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


def item_report(color: int):
    if FindTypeEx(INGOT, color, Ground()):
        log(f"{GetTooltip(FindItem())} left on the ground")


if __name__ == "__main__":
    SetFindDistance(2)
    target = get_craft_item()

    if not FindType(FORGE, Ground()):
        log("No forge found on the ground")
        exit(1)

    forge = FindItem()

    while not Dead():
        if not FindTypeEx(INGOT, target["color"], Ground()):
            log("No more ingots left")
            exit(1)

        ensure_tools(SMITHS_HAMMER)
        ensure_equipped(SMITHS_HAMMER, RhandLayer())
        cancel_targets()
        craft_item(target["item"], INGOT, target["color"])

        if FindType(target["item"], Backpack()) and FindCount() >= 10:
            hungry(1, Ground())

            while FindType(target["item"], Backpack()):
                started = GetNow()
                WaitTargetObject(FindItem())
                UseObject(forge)
                WaitJournalLine(
                    started, "You manage|You fail", 5 * 2000)

            stack_on_ground(INGOT, target["color"])
            item_report(target["color"])
            target = get_craft_item()

        Wait(100)
