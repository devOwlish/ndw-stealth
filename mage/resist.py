from helpers.general import hungry, init
from datetime import timedelta
from py_stealth import *


if __name__ == "__main__":
    init()
    eat_timer = GetNow()
    while not Dead():
        if GetNow() - eat_timer > timedelta(minutes=10):
            hungry(1, Backpack())
            eat_timer = GetNow()

        if GetHP(Self()) < (MaxHP()/2):
            UOSay("heal")
            Wait(5000)

        Wait(1000)
