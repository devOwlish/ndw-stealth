from .general import log, GLOBAL_DELAY
from py_stealth import (
    ObjAtLayer,
    LhandLayer,
    Count,
    Equipt,
    Disarm,
    GetType,
    Wait,
    FindTypeEx,
    FindType,
    FindFullQuantity,
    FindCount,
    Ignore,
    IgnoreReset,
    FindQuantity,
    MoveItems,
    DropHere,
    Drop,
    GetZ,
    GetX,
    Self,
    GetY,
    FindItem,
    Ground,
    Backpack,
    GetName,
    Grab,
    GetFoundList,
    GetTooltip,
    GetQuantity
)


def ensure_equipped(type: int, layer: int = LhandLayer()) -> bool:
    if (equipped_tool := ObjAtLayer(layer)) > 0:
        if GetType(equipped_tool) == type:
            return True

        log("Different item equipped, disarming")
        Disarm()

    log("No item equipped, trying to equip from backpack")

    if Count(type) < 1:
        log(message="No more items left in backpack")
        return False

    if not Equipt(layer, type):
        log("Failed to equip item")
        return False

    while ObjAtLayer(layer) == 0:
        Wait(GLOBAL_DELAY)

    log(f"Item equipped, items left in backpack: {Count(type)}")

    return True


def drop_here(item_id: int, quantity: int = 1) -> None:
    Drop(item_id, quantity, GetX(Self()), GetY(Self()), GetZ(Self()))
    Wait(delay_ms=GLOBAL_DELAY)


def stack_on_ground(type, color: int) -> None:
    pack_item = 0
    ground_item = 0
    FindType(type, Backpack())
    if FindFullQuantity() > 0:
        pack_item = FindItem()
    FindType(type, Ground())
    if FindFullQuantity() > 0:
        IgnoreReset()
    while True:
        FindTypeEx(type, color, Ground(), False)
        if FindCount() > 0:
            if FindQuantity() > 55000:
                Ignore(FindItem())
            else:
                ground_item = FindItem()
        FindTypeEx(type, color, Ground(), False)
        if FindCount() == 0 or ground_item != 0:
            break
    if (pack_item != 0) and (ground_item != 0):
        MoveItems(Backpack(), type, color, ground_item, 0, 0, 0, 1000)
    else:
        DropHere(pack_item)


def statistics_from_container(type: int, container: int = 0) -> None:
    if FindType(type, container):
        for item in GetFoundList():
            log(f"There's {GetTooltip(item)} in the container")


def ensure_item_from_ground(type: int, quantity: int = 1, threshold: int = 1) -> bool:
    if not FindType(type, Ground()):
        log(f"No {hex(type)} on the ground")
        return False

    ground_resource = FindItem()

    FindType(type, Backpack())
    log(f"Found {FindCount()}/{threshold} of {GetTooltip(FindItem())} in backpack")

    if not FindType(type, Backpack()) or FindCount() < threshold:
        log(f"{GetTooltip(ground_resource)} left on the ground")
        Grab(ground_resource, quantity)
        Wait(200)

    return True
