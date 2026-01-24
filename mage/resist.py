from helpers.general import hungry, init, log, cancel_targets
from helpers.types import DAGGER, BANDAGE
from datetime import timedelta
from py_stealth import *


PLAGUE_BEAST: int = 0x0307
TOTEM: int = 0x0084DDA6

EVAL: bool = False
ITEM_ID: bool = False


def check_hp():
    current_hp = GetHP(Self())
    max_hp = GetMaxHP(Self())
    if current_hp < (max_hp / 3):
        heal()

    if GetHP(Self()) < (MaxHP()/2):
        UOSay("heal")
        Wait(5000)


def heal() -> None:
    if GetHP(Self()) < GetMaxHP(Self()):
        started = GetNow()
        cancel_targets()

        WaitTargetSelf()
        UseType(BANDAGE, 0xFFFF)
        WaitJournalLine(
            started,
            "You fail|could not|the poison|full|You have healed|cured",
            max_wait_ms=10 * 1000
        )


if __name__ == "__main__":
    init()
    eat_timer = GetNow()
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

        UseSkill("Spirit Speak")
        Wait(10000)

        if ITEM_ID:
            WaitTargetType(DAGGER)
            UseSkill("Item Identification")
            Wait(1200)

        if EVAL:
            WaitTargetObject(TOTEM)
            UseSkill("Evaluate Intelligence")
            Wait(10000)

        Wait(1000)
