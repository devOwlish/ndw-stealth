from helpers.general import hungry, init
from helpers.items import ensure_item_from_ground
from helpers.general import log
from helpers.types import MANDRAKE_ROOT, SULFUROUS_ASH, GARLIC
from py_stealth import *


if __name__ == "__main__":
    init()
    while not Dead():
        for reagent in [MANDRAKE_ROOT, SULFUROUS_ASH, GARLIC]:
            if not ensure_item_from_ground(reagent, 100):
                exit(1)

        if Mana() < MaxMana() - 30:
            hungry(1, Backpack())
            while Mana() < MaxMana():
                UseSkill("Meditation")
                Wait(delay_ms=10000)

        started = GetNow()

        UseSkill("Spirit Speak")
        WaitJournalLine(started, "You contact|You are already|You fail", 10000)

        if InJournalBetweenTimes("You contact|You are already", started, GetNow()) > 0:
            log("Casting Dispel on self")
            WaitTargetSelf()
            Cast("Dispel")
            Wait(15000)
        else:
            Wait(10000)
