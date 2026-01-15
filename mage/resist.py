from helpers.general import hungry, init, log
from helpers.types import DAGGER
from datetime import timedelta
from py_stealth import *


PLAGUE_BEAST: int = 0x0307
TOTEM: int = 0x0084DDA6

EVAL: bool = True
ITEM_ID: bool = True


def check_hp():
    if GetHP(Self()) < (MaxHP()/2):
        UOSay("heal")
        Wait(5000)


if __name__ == "__main__":
    init()
    eat_timer = GetNow()
    spiritspeak_timer = GetNow()
    attack_timer = GetNow()
    SetFindDistance(20)
    while not Dead():
        check_hp()
        if GetNow() - attack_timer > timedelta(minutes=1):
            FindType(PLAGUE_BEAST, Ground())
            log(f"Found {len(GetFoundList())} plague beasts")
            for target in GetFoundList():
                Attack(target)
                Wait(100)
            attack_timer = GetNow()

        if GetNow() - eat_timer > timedelta(minutes=10):
            hungry(1, Backpack())
            eat_timer = GetNow()

        if GetNow() - spiritspeak_timer > timedelta(seconds=10):
            UseSkill("Spirit Speak")
            spiritspeak_timer = GetNow()

        if ITEM_ID:
            WaitTargetType(DAGGER)
            UseSkill("Item Identification")
            Wait(1200)

        if EVAL:
            WaitTargetObject(TOTEM)
            UseSkill("Evaluate Intelligence")
            Wait(11000)

        Wait(1000)
