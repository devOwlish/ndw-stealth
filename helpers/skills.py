from py_stealth import (
    UseSkill,
    WaitTargetObject,
    Wait,
    FindType,
    FindItem
)
from .general import GLOBAL_DELAY


def arms_lore(target: int) -> None:
    if not FindType(target):
        return

    WaitTargetObject(FindItem())
    UseSkill("Arms Lore")
    Wait(2 * GLOBAL_DELAY)
