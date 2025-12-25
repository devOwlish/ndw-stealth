from py_stealth import *

if __name__ == "__main__":
    while True:
        while not Dead():
            if GetHP(Self()) < GetMaxHP(Self())/100)*50:
                print("Low hp, healing")
                UOSay("heal")
                Wait(10000)
            Wait(1000)
        Wait(1000)
