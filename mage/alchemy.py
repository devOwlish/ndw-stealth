from helpers.general import hungry, init
from helpers.items import ensure_item_from_ground, stack_on_ground
from helpers.general import log
from helpers.types import NIGHTSHADE, EMPTY_BOTTLE, HEATING_STANG
from py_stealth import *
from datetime import timedelta

TARGET_TYPE: int = 0x0F0A
TARGET_NAME: str = "a poison potion"
REAGENTS: list[int] = [NIGHTSHADE]
TRASH_CAN: int = 0x6783DB49

if __name__ == "__main__":
    CancelMenu()
    AutoMenu("Make what", TARGET_NAME)
    init()

    last_eat = datetime.now()
    while not Dead():
        if GetNow() - last_eat > timedelta(minutes=10):
            hungry(1, Ground())
            last_eat = GetNow()

        for reagent in REAGENTS + [EMPTY_BOTTLE]:
            if not ensure_item_from_ground(reagent, 100):
                exit(1)

        if Mana() < 20:
            hungry(1, Ground())
            while Mana() < MaxMana():
                UseSkill("Meditation")
                Wait(delay_ms=10000)

        WaitTargetType(REAGENTS[0])
        WaitGump(0)
        UseType(HEATING_STANG, 0xFFFF)
        Wait(delay_ms=3000)

        while FindType(TARGET_TYPE, Backpack()):
            MoveItem(FindItem(), 1, TRASH_CAN, 0, 0, 0)
            Wait(100)
