from helpers.general import hungry
from py_stealth import *

# TARGET = 0x4B099DB4
TARGET = Self()
SPELL = "Recall"


if __name__ == "__main__":
    while not Dead():
        if not IsObjectExists(TARGET):
            exit(1)

        WaitTargetObject(TARGET)
        Cast(SPELL)
        Wait(7000)

        if Mana() < MaxMana() - 30:
            hungry(1, Backpack())
            while Mana() < MaxMana():
                UseSkill("Meditation")
                Wait(delay_ms=10000)
