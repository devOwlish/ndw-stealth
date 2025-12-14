from py_stealth import *
from helpers.general import (
    cancel_targets,
    init,
    hungry,
    GLOBAL_DELAY
)
from helpers.types import BANDAGE, ORE
from helpers.items import ensure_item_from_ground
from datetime import datetime, timedelta

POINT = [2567, 484]


def heal():
    if GetHP(Self()) < GetMaxHP(Self()) - 30:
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
    last_eat = datetime.now()
    hungry(1, Ground())
    while not Dead():
        if datetime.now() - last_eat > timedelta(minutes=10):
            hungry(1, Ground())
            last_eat = datetime.now()

        ensure_item_from_ground(BANDAGE, 100)
        heal()
        Wait(GLOBAL_DELAY)
