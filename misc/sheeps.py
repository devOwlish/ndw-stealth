from py_stealth import *
from helpers.general import hungry, init
from helpers.items import stack_on_ground, statistics_from_container
from helpers.skills import arms_lore
from helpers.types import SHEEP_UNCUT, DAGGER, WOOL
from datetime import datetime, timedelta

POINT = [2605, 324]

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
            stack_on_ground(WOOL, 0x0000)
            Wait(2000)
            statistics_from_container(WOOL)

        arms_lore(DAGGER, delay=10000)

        if datetime.now() - last_eat > timedelta(minutes=10):
            hungry(1, Ground())
            last_eat = datetime.now()
