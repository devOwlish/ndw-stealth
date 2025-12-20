from helpers.general import hungry, init
from helpers.items import ensure_item_from_ground, stack_on_ground
from helpers.general import log
from helpers.types import NIGHTSHADE, EMPTY_BOTTLE, HEATING_STANG
from py_stealth import *

TARGET_TYPE = 0x0F0A
TARGET_NAME = "a poison potion"
REAGENTS = [NIGHTSHADE]

if __name__ == "__main__":
    CancelMenu()
    AutoMenu("Make what", TARGET_NAME)
    init()
    while not Dead():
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
        Wait(delay_ms=5000)

        if FindType(TARGET_TYPE, Backpack()) and FindCount() > 20:
            stack_on_ground(TARGET_TYPE, 0xFFFF)
