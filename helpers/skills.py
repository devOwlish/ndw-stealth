from py_stealth import (
    UseSkill,
    WaitTargetObject,
    Wait,
    FindType,
    FindItem
)
from .general import cancel_targets


def arms_lore(target: int, delay: int = 10000) -> None:
    if not FindType(target):
        return

    cancel_targets()
    WaitTargetObject(FindItem())
    UseSkill("Arms Lore")
    Wait(delay)
