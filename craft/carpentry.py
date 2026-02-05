from py_stealth import *
from helpers.general import (
    log,
    cancel_targets,
    hungry,
)
from helpers.types import LOGS, TINKER_TOOL
from helpers.craft import craft_item, ensure_tools
from datetime import datetime as dt

TRASH: int = 0x689FE28F
TOOL: int = 0x10E5
RESOURCE: int = LOGS


def get_craft_item() -> dict:
    skill = GetSkillCurrentValue("Carpentry")
    item = {}

    log(f"Current Carpentry skill: {skill}")
    rules = [
        (40, {"item": 0x0F64, "color": 0x0000, "name": "Torch"}),
        (52, {"item": 0x13B3, "color": 0x0000, "name": "Club"}),
        (60, {"item": 0x1B7A, "color": 0x0000, "name": "Wooden Shield"}),
        (78, {"item": 0x0E8A, "color": 0x0000, "name": "Quarter Staff"}),
        (100, {"item": 0x0E81, "color": 0x0000, "name": "Shepherd's Crook"}),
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


def item_report():
    if FindType(RESOURCE, Ground()):
        log(f"{GetTooltip(FindItem())} left on the ground")


if __name__ == "__main__":
    SetFindDistance(1)
    target = get_craft_item()

    while not Dead():
        if not FindType(RESOURCE, Ground()):
            log("No more resources left")
            exit(1)

        now = dt.now()
        cancel_targets()
        ensure_tools(TINKER_TOOL)
        ensure_tools(TOOL)
        craft_item(TOOL, target["item"], RESOURCE, target["color"])

        if FindType(target["item"], Backpack()) and FindCount() >= 10:
            hungry(1, Ground())
            item_report()
            while FindType(target["item"], Backpack()):
                MoveItem(FindItem(), -1, TRASH, 0, 0, 0)
                Wait(100)

        Wait(100)
