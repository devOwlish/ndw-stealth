from py_stealth import *
from helpers.general import hungry

PLANTS = [
    0x18E0,  # Mandrake Root
]


def check_gump() -> None:
    gumps = GetGumpsCount()
    if gumps > 0:
        print(f"Gumps detected: {gumps}, closing them")
        for idx in range(0, gumps):
            CloseSimpleGump(idx)
        WaitGump(0)


def harvest_plant(plant_id: int) -> None:
    print(f"Harvesting plant: {hex(plant_id)}")

    started = GetNow()

    UseObject(plant_id)

    WaitJournalLine(
        started, "Harvest again to destroy|That has already", max_wait_ms=30 * 1000)


def run():
    check_gump()
    FindTypesArrayEx(PLANTS, [0x0000], [Ground()], False)
    for plant in GetFoundList():
        x, y = GetX(plant), GetY(plant)
        print(f"Harvesting plant at {x}, {y}")
        newMoveXY(x, y, True, 0, 0)
        harvest_plant(plant)
        Wait(2000)
        check_gump()

    Wait(2 * 60 * 1000)
    hungry(1, Backpack())


if __name__ == "__main__":
    SetFindDistance(20)
    check_gump()
    while not Dead():
        run()
