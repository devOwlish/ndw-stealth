from helpers.general import hungry, init
from datetime import timedelta
from py_stealth import *


def check_hp():
    if GetHP(Self()) < (MaxHP()/2):
        UOSay("heal")
        Wait(5000)


if __name__ == "__main__":
    init()
    eat_timer = GetNow()
    spiritspeak_timer = GetNow()
    while not Dead():
        check_hp()
        if GetNow() - eat_timer > timedelta(minutes=10):
            hungry(1, Backpack())
            eat_timer = GetNow()

        if GetNow() - spiritspeak_timer > timedelta(seconds=10):
            UseSkill("Spirit Speak")
            spiritspeak_timer = GetNow()

        Wait(1000)
