from helpers.general import hungry
from helpers.items import ensure_item_from_ground
from helpers.types import MANDRAKE_ROOT, SULFUROUS_ASH, GARLIC, NIGHTSHADE
from py_stealth import *

TARGET = 0x67B0A536
# TARGET = Self()
MANA_THRESHOLD = 20
SPELL = "Recall"
REAGENTS = [NIGHTSHADE]


if __name__ == "__main__":
    while not Dead():
        for reagent in REAGENTS:
            if not ensure_item_from_ground(reagent, 100):
                exit(1)

        if not IsObjectExists(TARGET):
            exit(1)

        WaitTargetObject(TARGET)
        Cast(SPELL)
        Wait(7000)

        if Mana() < MaxMana() - MANA_THRESHOLD:
            hungry(1, Backpack())
            while Mana() < MaxMana():
                UseSkill("Meditation")
                Wait(delay_ms=10000)
