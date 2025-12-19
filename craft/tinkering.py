from py_stealth import *
from helpers.general import (
    log,
    cancel_targets,
    GLOBAL_DELAY
)
from helpers.types import LOGS, INGOT, TINKER_TOOL, LOCKPICK, BLANK_SCROLL, GLASS, EMPTY_BOTTLE
from helpers.colors import COPPER
from helpers.general import hungry
from helpers.items import stack_on_ground, statistics_from_container
from helpers.craft import craft_item

MATERIAL = GLASS
MATERIAL_COLOR = 0x0973
CRAFTED_ITEM = EMPTY_BOTTLE
STACK = True
TRASH_CAN = 0x670426FD


def ensure_tools():
    while Count(TINKER_TOOL) < 3:
        craft_item(TINKER_TOOL, TINKER_TOOL, INGOT, COPPER)


if __name__ == "__main__":
    while not Dead():
        if not FindTypeEx(MATERIAL, MATERIAL_COLOR, Ground()):
            log("No material left")
            exit(1)
        log(f"Material left: {FindFullQuantity()}")

        while FindType(CRAFTED_ITEM, Backpack()):
            if STACK:
                stack_on_ground(CRAFTED_ITEM, 0xFFFF)
                statistics_from_container(CRAFTED_ITEM, Ground())
            else:
                MoveItem(FindItem(), 1, TRASH_CAN, 0, 0, 0)
                Wait(100)

        hungry(1, Ground())
        ensure_tools()

        for _ in range(20):
            craft_item(TINKER_TOOL, CRAFTED_ITEM, MATERIAL, MATERIAL_COLOR)
