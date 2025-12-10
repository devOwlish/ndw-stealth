from py_stealth import *
from helpers.general import (
    log,
    cancel_targets,
    move,
    init,
    hungry,
    GLOBAL_DELAY
)
from helpers.types import BANDAGE


def heal():
    if GetHP(Self()) < GetMaxHP(Self()):
        started = GetNow()
        cancel_targets()
        UseType(BANDAGE, 0xFFFF)
        if WaitForTarget(GLOBAL_DELAY):
            WaitTargetSelf()
            WaitJournalLine(
                started, "You fail|could not|the poison|full|You have healed|cured", 10 * GLOBAL_DELAY)
            Wait(GLOBAL_DELAY)


if __name__ == "__main__":
    init()
    SetFindDistance(10)
    while not Dead():
        for notoriety in [3, 4, 6]:
            while FindNotoriety(0xFFFF, notoriety):
                log(f"Found hostile target: {GetName(FindItem())}")
                while IsObjectExists(FindItem()):
                    NewMoveXY(GetX(FindItem()), GetY(
                        FindItem()), True, 1, False)
                    Attack(FindItem())
                    Wait(100)
                heal()
                log(f"Hostile target down")
                Wait(1000)
        move(2567, 485)
