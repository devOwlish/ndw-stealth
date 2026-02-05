from py_stealth import *
from helpers.general import (
    log,
    cancel_targets,
    GLOBAL_DELAY
)
from helpers.types import LOGS, INGOT, TINKER_TOOL, LOCKPICK, BLANK_SCROLL, GLASS, EMPTY_BOTTLE, BLANK_MAP
from helpers.colors import COPPER
from helpers.general import hungry
from helpers.items import stack_on_ground, statistics_from_container
from helpers.craft import craft_item, ensure_tools

# MATERIAL = GLASS
# MATERIAL_COLOR = 0x0973
# CRAFTED_ITEM = EMPTY_BOTTLE
# STACK = True

MATERIAL = INGOT
MATERIAL_COLOR = COPPER
CRAFTED_ITEM = LOCKPICK
STACK = True

# MATERIAL = LOGS
# MATERIAL_COLOR = 0x0000
# CRAFTED_ITEM = BLANK_SCROLL
# STACK = True

# MATERIAL = LOGS
# MATERIAL_COLOR = 0x0000
# CRAFTED_ITEM = BLANK_MAP
# STACK = True


# MATERIAL = GLASS
# MATERIAL_COLOR = 0x0609
# CRAFTED_ITEM = 0x1F14
# STACK = False

TRASH_CAN = 0x6781CB17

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
        ensure_tools(TINKER_TOOL)

        for _ in range(20):
            craft_item(TINKER_TOOL, CRAFTED_ITEM, MATERIAL, MATERIAL_COLOR)
