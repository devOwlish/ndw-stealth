from helpers.general import hungry, init
from helpers.items import ensure_item_from_ground, stack_on_ground, statistics_from_container
from helpers.general import log, cancel_targets
from helpers.types import GARLIC, MANDRAKE_ROOT, BLACK_PEARL, BLOOD_MOSS, SULFUROUS_ASH, BLANK_SCROLL, SPELLBOOK, NIGHTSHADE
from py_stealth import *

# REAGENTS: list[int] = [NIGHTSHADE]
# SPELL: str = "Poison"
# CIRCLE: int = 3
# SCROLL: int = 0x1F40

# REAGENTS: list[int] = [MANDRAKE_ROOT, BLACK_PEARL, BLOOD_MOSS]
# SPELL: str = "Recall"
# CIRCLE: int = 4
# SCROLL: int = 0x1F4C

# REAGENTS: list[int] = [MANDRAKE_ROOT, SULFUROUS_ASH, GARLIC]
# SPELL: str = "Dispel"
# CIRCLE: int = 6
# SCROLL: int = 0x1F55

REAGENTS: list[int] = [MANDRAKE_ROOT, BLACK_PEARL, SULFUROUS_ASH]
SPELL: str = "Gate Travel"
CIRCLE: int = 7
SCROLL: int = 0x1F60


def target_object(object: int) -> bool:
    cancel_targets()
    if not WaitForTarget(5000):
        log(f"WaitForTarget has timed out")
        Wait(delay_ms=1000)
        return False

    TargetToObject(object)
    return True


if __name__ == "__main__":
    init()
    SetFindVertical(20)
    SetFindDistance(3)
    CancelMenu()
    AutoMenu('Select a Circle', f'Circle {CIRCLE} Spells')
    AutoMenu('Select a Spell', SPELL)
    while not Dead():
        for reagent in REAGENTS + [BLANK_SCROLL]:
            if not ensure_item_from_ground(reagent, 100):
                exit(1)

        if Mana() < 30:
            while Mana() < MaxMana():
                UseSkill("Meditation")
                Wait(10000)

        started = GetNow()
        UseSkill("Inscription")

        if not target_object(FindType(BLANK_SCROLL, Backpack())):
            log("Failed to target blank scroll")
            continue

        if not target_object(FindTypeEx(SPELLBOOK, 0x0000, Backpack())):
            log("Failed to target self")
            continue

        WaitJournalLine(started, "You fail|You create", 10000)

        if FindType(SCROLL, Backpack()) and Count(SCROLL) > 20:
            stack_on_ground(SCROLL, 0x0000)
            statistics_from_container(SCROLL, Ground())
            hungry(1, Ground())
