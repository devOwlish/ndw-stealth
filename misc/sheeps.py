from py_stealth import *
from helpers.general import hungry, init, cancel_targets
from helpers.items import stack_on_ground, statistics_from_container
from helpers.skills import arms_lore
from helpers.types import SHEEP_UNCUT, DAGGER, WOOL, SPINNING_WHEEL, LOOM, YARN, BOLT_OF_CLOTH
from datetime import datetime, timedelta

POINT = [2601, 324]


def process_wool():
    while FindType(WOOL, Backpack()):
        started = GetNow()
        cancel_targets()
        WaitTargetObject(FindType(SPINNING_WHEEL, Ground()))
        UseType(WOOL, 0xFFFF)
        WaitJournalLine(started, "You spin", 20 * 1000)


def process_yarn():
    while FindType(YARN, Backpack()) and FindFullQuantity() >= 5:
        print("Processing yarn into bolt of cloth")

        started = GetNow()
        cancel_targets()
        WaitTargetObject(FindType(LOOM, Ground()))
        UseType(YARN, 0xFFFF)
        WaitJournalLine(started, "You use", 20 * 1000)


if __name__ == "__main__":
    SetFindDistance(5)
    init()
    last_eat = datetime.now()

    while not Dead() and Connected():
        while FindType(SHEEP_UNCUT, Ground()):
            NewMoveXY(GetX(FindItem()), GetY(FindItem()), True, 1, False)
            WaitTargetObject(FindItem())
            UseType(DAGGER, 0xFFFF)
            Wait(2000)

        if Count(WOOL) > 0:
            NewMoveXY(POINT[0], POINT[1], True, 1, False)
            process_wool()
            process_yarn()
            stack_on_ground(BOLT_OF_CLOTH, 0x0000)
            Wait(2000)
            statistics_from_container(BOLT_OF_CLOTH)

        arms_lore(DAGGER, delay=10000)

        if datetime.now() - last_eat > timedelta(minutes=10):
            hungry(1, Ground())
            last_eat = datetime.now()
