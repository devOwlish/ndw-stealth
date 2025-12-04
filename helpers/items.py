from .general import log, GLOBAL_DELAY
from py_stealth import (
    ObjAtLayer,
    LhandLayer,
    Count,
    Equipt,
    Disarm,
    GetType,
    Wait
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

    if not Equipt(LhandLayer(), type):
        log("Failed to equip item")
        return False

    while ObjAtLayer(LhandLayer()) == 0:
        Wait(GLOBAL_DELAY)

    log(f"Item equipped, items left in backpack: {Count(type)}")

    return True
