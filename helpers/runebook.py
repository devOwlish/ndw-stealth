from .gumps import wait_for_gump
from .general import log
from .types import GATE_TRAVEL_SCROLL
import re
from py_stealth import (
    FindTypeEx,
    Backpack,
    GetTooltip,
    GetFoundList,
    FindType,
    GetMana,
    MoveItem,
    FindItem,
    UseObject,
    Wait,
    GetX,
    GetY,
    GetZ,
    Self,
)
RUNEBOOK_TYPE = 0x0EFA
RUNEBOOK_COLOR = 0x021E


def find_runebook(name: str) -> int:
    if not FindTypeEx(RUNEBOOK_TYPE, RUNEBOOK_COLOR, Backpack()):
        log("No runebook found in backpack")
        return 0

    for runebook in GetFoundList():
        if name in GetTooltip(runebook):
            log(f"Found runebook: {GetTooltip(runebook)}")
            return runebook

    log(f"No runebook named {name} found in backpack")
    return 0


def recharge_runebook(runebook_name: str, amount: int) -> bool:
    if not FindType(GATE_TRAVEL_SCROLL, Backpack()):
        log("No Gate Travel Scrolls found in backpack to recharge runebook")
        return False

    scrolls = FindItem()
    runebook = find_runebook(runebook_name)

    if not runebook:
        return False

    MoveItem(scrolls, amount, runebook, 0, 0, 0)
    Wait(1000)

    log("Runebook recharged")
    return True


def get_charges(runebook_name: int) -> int:
    charges_pattern = r'^\w+\s\(charges:\s(\d+)\)$'
    runebook = find_runebook(runebook_name)

    if not runebook:
        log("Runebook not found")
        return 0

    tooltip = GetTooltip(runebook)
    match = re.search(charges_pattern, tooltip)
    if not match:
        log("Failed to parse runebook charges from tooltip")
        return 0
    log(f"Runebook charges: {match.group(1)}")
    return int(match.group(1))


def recall(runebook_name: str, rune_index: int) -> bool:
    while GetMana(Self()) < 70:
        log(f"Waiting for >= 70 mana to recall, current: {GetMana(Self())}")
        Wait(10000)

    original_coordinates = (GetX(Self()), GetY(Self()), GetZ(Self()))
    attemps = 0
    runebook_id = find_runebook(runebook_name)

    if not runebook_id:
        return False

    for attemps in range(5):
        log(
            f"Attempting to recall using rune index {rune_index}, attempt {attemps + 1}")
        UseObject(runebook_id)
        Wait(1000)
        wait_for_gump(Self(), 600+rune_index)

        Wait(10000)

        if (GetX(Self()), GetY(Self()), GetZ(Self())) != original_coordinates:
            log("Recall successful")
            return True

    log("Recall failed after multiple attempts")
    return False
