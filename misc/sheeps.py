from py_stealth import *
from helpers.general import log, init
from helpers.items import stack_on_ground
from helpers.skills import arms_lore
from helpers.types import SHEEP_UNCUT, DAGGER, WOOL

POINT = [2605, 324]

if __name__ == "__main__":
    init()
    while not Dead() and Connected():
        while FindType(SHEEP_UNCUT, Ground()):
            NewMoveXY(GetX(FindItem()), GetY(FindItem()), True, 1, False, True)
            WaitTargetObject(FindItem())
            UseType(DAGGER, 0xFFFF)
            Wait(2000)

        if Count(WOOL) > 0:
            NewMoveXY(*POINT, True, 1, False, True)
            stack_on_ground(WOOL, 0x0000)
            log(f"Stacked wool on the ground")

        arms_lore(DAGGER, delay=10000)
