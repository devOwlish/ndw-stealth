from py_stealth import (
    FindTypeEx,
    Ground,
    GetNow,
    WaitTargetObject,
    UseType,
    WaitJournalLine,
    FindItem,
    Self,
    Count,
    Wait
)

from .general import log, GLOBAL_DELAY
from .gumps import wait_for_gump
from .types import INGOT, TINKER_TOOL
from .colors import COPPER


def ensure_tools(tool: int) -> None:
    while Count(TINKER_TOOL) < 3:
        tinker_item(TINKER_TOOL)
    while Count(tool) < 3:
        tinker_item(tool)


def tinker_item(gump_button: int) -> bool:
    return craft_item(TINKER_TOOL, gump_button, INGOT, COPPER)


def tinker_item_colored(gump_button: int, color: int) -> bool:
    return craft_item(TINKER_TOOL, gump_button, INGOT, color)


def craft_item(tool: int, gump_button: int, resource: int, color: int) -> bool:
    if not FindTypeEx(resource, color, Ground(), False):
        log(f"No {hex(color)} {hex(resource)} on the ground to tinker")
        return False

    started = GetNow()
    WaitTargetObject(FindItem())
    UseType(tool, 0xFFFF)
    wait_for_gump(Self(), gump_button)
    WaitJournalLine(
        started, "You create|You destroy|You failed|You make", 10 * GLOBAL_DELAY)

    return True
