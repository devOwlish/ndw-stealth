from .general import log, disconnect, GLOBAL_DELAY
from py_stealth import (
    LastContainer,
    ObjAtLayer,
    BankLayer,
    Backpack,
    UOSay,
    FindTypesArrayEx,
    GetFoundList,
    MoveItem,
    Wait,
    UseObject,
    FindTypeEx,
    Grab,
    FindQuantity
)


def open_bank() -> bool:
    while LastContainer() != Backpack():
        UseObject(Backpack())
        Wait(GLOBAL_DELAY)

    attempt = 0
    while LastContainer() != ObjAtLayer(BankLayer()):
        attempt += 1
        if attempt > 10:
            log("Failed to open bank 10 times a row")
            disconnect()
        UOSay("bank")
        Wait(GLOBAL_DELAY)

    return True


def put_into_bank(type: int) -> bool:
    if not open_bank():
        return False

    if FindTypesArrayEx([type], [0xFFFF], [Backpack()], False):
        for _item in GetFoundList():
            MoveItem(_item, -1, LastContainer(), 0, 0, 0)
            Wait(GLOBAL_DELAY)

    return True


def withdraw_stackable_from_bank(type: int, quantity: int, color: int = 0xFFFF) -> bool:
    if not open_bank():
        return False

    if item := FindTypeEx(type, color, LastContainer(), False):
        if FindQuantity() < quantity:
            log(
                f"Not enough items in bank: {FindQuantity()} < {quantity}")
            return False

        Grab(item, quantity)
        log(f"Items left in bank: {FindQuantity()-quantity}")
        Wait(GLOBAL_DELAY)
        return True

    return False
