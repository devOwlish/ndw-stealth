from py_stealth import (
    FindTypeEx,
    Ground,
    GetNow,
    WaitTargetObject,
    UseType,
    WaitJournalLine,
    FindItem,
    Wait
)

from .general import log, GLOBAL_DELAY
from .gumps import wait_for_gump
from .types import INGOT, TINKER_TOOL
from .colors import COPPER


TINKERING_GUMP_SERIAL = 0x008222E6

PICKAXE_GUMP_BUTTON = 3717
TINKER_TOOLS_GUMP_BUTTON = 7865


def tinker_item(gump_serial: int, gump_button: int) -> bool:
    if not FindTypeEx(INGOT, COPPER, Ground(), False):
        log("No copper ingots on the ground to tinker")
        return False

    started = GetNow()
    WaitTargetObject(FindItem())
    UseType(TINKER_TOOL, 0xFFFF)
    wait_for_gump(gump_serial, gump_button)
    WaitJournalLine(
        started, "You create|You destroy", 10 * GLOBAL_DELAY)
    Wait(GLOBAL_DELAY)

    return True
