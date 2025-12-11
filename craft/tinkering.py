from py_stealth import *
from helpers.general import (
    log,
    cancel_targets,
    GLOBAL_DELAY
)
from helpers.types import LOGS, INGOT, TINKER_TOOL, LOCKPICK, BLANK_SCROLL
from helpers.colors import COPPER
from helpers.general import hungry
from helpers.items import stack_on_ground
from helpers.craft import tinker_item_color

MATERIAL = LOGS
MATERIAL_COLOR = 0x0000
# CRAFTED_ITEM = 0x0A27
CRAFTED_ITEM = BLANK_SCROLL
STACK = True
TRASH_CAN = 0x670426FD


def ensure_tools():
    while Count(TINKER_TOOL) < 3:
        tinker_item_color(TINKER_TOOL, INGOT, COPPER)


if __name__ == "__main__":
    while not Dead():
        if not FindTypeEx(MATERIAL, MATERIAL_COLOR, Ground()):
            log("No material left")
            exit(1)
        log(f"Material left: {FindFullQuantity()}")

        while FindTypeEx(CRAFTED_ITEM, MATERIAL_COLOR, Backpack()):
            if STACK:
                stack_on_ground(CRAFTED_ITEM, MATERIAL_COLOR)
            else:
                MoveItem(FindItem(), 1, TRASH_CAN, 0, 0, 0)
                Wait(100)

        hungry(1, Ground())
        ensure_tools()

        for _ in range(10):
            tinker_item_color(CRAFTED_ITEM, MATERIAL, MATERIAL_COLOR)
