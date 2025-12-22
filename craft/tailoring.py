from py_stealth import *
from helpers.general import (
    log,
    cancel_targets,
    hungry,
)
from helpers.types import SEWING_KIT, CLOTH, SCISSORS
from helpers.craft import craft_item, ensure_tools
from helpers.items import stack_on_ground
from datetime import datetime as dt


def get_craft_item() -> dict:
    skill = GetSkillCurrentValue("Tailoring")
    item = {}

    log(f"Current Tailoring skill: {skill}")
    rules = [
        (60, {"item": 0x1F7B, "color": 0x0000, "name": "Doublet"}),
        (70, {"item": 0x1F01, "color": 0x0000, "name": "Plain Dress"}),
        (80, {"item": 0x1FFD, "color": 0x0000, "name": "Surcoat"}),
        (110, {"item": 0x1EFF, "color": 0x0000, "name": "Fancy Dress"}),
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
    if FindType(CLOTH, Ground()):
        log(f"{GetTooltip(FindItem())} left on the ground")


if __name__ == "__main__":
    target = get_craft_item()
    SetFindDistance(2)
    while not Dead():
        if not FindType(CLOTH, Ground()):
            log("No more cloth left")
            exit(1)

        for tool in [SEWING_KIT, SCISSORS]:
            ensure_tools(tool)

        cancel_targets()
        craft_item(SEWING_KIT, target["item"], CLOTH, 0x0000)

        if FindType(target["item"], Backpack()) and FindCount() >= 30:
            hungry(1, Ground())

            while FindType(target["item"], Backpack()):
                WaitTargetObject(FindItem())
                UseType(SCISSORS, 0xFFFF)
                Wait(500)

            stack_on_ground(CLOTH, 0x0000)
            target = get_craft_item()
            item_report()

        Wait(100)
