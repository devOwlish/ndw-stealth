from py_stealth import *
from helpers.general import (
    log,
    cancel_targets,
    move,
    init,
    hungry,
    GLOBAL_DELAY
)
from helpers.types import BANDAGE, ORE
from datetime import datetime, timedelta

# Mine
# POINT = [2567, 484]
# Brigands
POINT = [2517, 590]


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
    SetFindDistance(20)
    last_eat = datetime.now()
    hungry(1, Backpack())
    while not Dead():
        if datetime.now() - last_eat > timedelta(minutes=10):
            hungry(1, Backpack())
            last_eat = datetime.now()

        if FindNotoriety(0xFFFF, 6):
            log(f"Found hostile target: {GetName(FindItem())}")
            while IsObjectExists(FindItem()):
                NewMoveXY(GetX(FindItem()), GetY(
                    FindItem()), True, 1, False)
                Attack(FindItem())
                Wait(100)
            heal()
            log(f"Hostile target down")
            Wait(1000)

            # if FindType(0x2006, Ground()):
            #     corpse = FindItem()
            #     log("Found a corpse, looting")
            #     UseObject(corpse)
            #     Wait(GLOBAL_DELAY)
            #     if FindType(ORE, corpse):
            #         if GetColor(FindItem()) == 0x05D7:
            #             log("Found ore of unexpected color in corpse, skipping")
            #             Ignore(FindItem())

            #         for item in GetFoundList():
            #             Grab(item, 100)
            #             Wait(GLOBAL_DELAY)
            #     Ignore(corpse)
            #     log("Finished looting corpse")
            move(*POINT, 0)
