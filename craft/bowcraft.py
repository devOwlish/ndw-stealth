from py_stealth import *
from helpers.general import (
    log,
    cancel_targets,
    init
)
from helpers.types import SHAFT, FEATHER, ARROW
from helpers.colors import COPPER
from helpers.general import hungry
from helpers.items import stack_on_ground


def item_report(type: int):
    if FindType(type, Ground()):
        log(f"{GetTooltip(FindItem())} left on the ground")


def ensure_resources():
    for resource in [SHAFT, FEATHER]:
        if not FindType(resource, Ground()):
            log(f"No {hex(resource)} on the ground to craft bows")
            exit(1)

        ground_resource = FindItem()

        if not FindType(resource, Backpack()):
            Grab(ground_resource, 1)
            Wait(200)


if __name__ == "__main__":
    init()

    if MenuHookPresent():
        CancelMenu()

    AutoMenu("What", "Arrow")
    while not Dead():
        cancel_targets()
        ensure_resources()
        started = GetNow()
        WaitTargetType(SHAFT)
        UseType(FEATHER, 0x0000)
        WaitJournalLine(started, "You create|You destroy", 10000)
        Wait(100)

        if Count(ARROW) > 100:
            stack_on_ground(ARROW, 0x0000)
            hungry(1, Ground())
            for item in [SHAFT, FEATHER, ARROW]:
                item_report(item)
