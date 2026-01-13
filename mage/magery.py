from helpers.general import hungry
from helpers.items import ensure_item_from_ground
from helpers.types import BLACK_PEARL, BLOOD_MOSS, MANDRAKE_ROOT
from py_stealth import *

TARGET = 0x67B0A536
MANA_THRESHOLD = 50
SPELL = "Recall"
REAGENTS = [BLACK_PEARL, BLOOD_MOSS, MANDRAKE_ROOT]


if __name__ == "__main__":
    SetFindVertical(20)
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
