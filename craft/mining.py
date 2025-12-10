from py_stealth import *
from helpers.config import get_character_config
from helpers.general import (
    log,
    cancel_targets,
    move,
    handle_death,
    init,
    hungry,
    GLOBAL_DELAY
)
from helpers.gathering import find_tiles
from helpers.items import ensure_equipped, stack_on_ground, drop_here
from helpers.types import CAVE_TILES, PICKAXE, ORE, DAGGER, INGOT
from helpers.skills import arms_lore
from helpers.boat import enter_boat, exit_boat
from datetime import datetime as dt


NEXT_TILE_MESSAGES = [
    "too far",
    "You stop",
    "reach that",
    "does not seem to exist",
    "not enough",
    "no more ore",
    "together",
    "cannot see",
    "cannot be used",
    "broke"
]

JOURNAL_TIMEOUT_MS = 10 * 60 * 1000
WEIGHT_MARGIN = 40
SMELT_MARGIN = 60
GRAB_MARGIN = 20

# def grab_from_container(type: int, color: int, qty: int, container: int) -> bool:
#     if FindTypeEx(type, color, container) and FindQuantity() >= qty:
#         Grab(FindItem(), qty)
#         Wait(1000)
#         log("Got item from bank")
#         return True
#     log("Failed to get item from bank", "ERROR")
#     return False


def harvest(tile: tuple[int, int, int, int]) -> bool:
    log(f"Harvesting tile at {tile}")

    started = dt.now()
    cancel_targets()

    UseObject(ObjAtLayer(RhandLayer()))
    if not WaitForTarget(GLOBAL_DELAY):
        log("Failed to get target for")
        return False

    WaitTargetTile(*tile)
    res = WaitJournalLine(started, "|".join(
        NEXT_TILE_MESSAGES), JOURNAL_TIMEOUT_MS)
    Wait(GLOBAL_DELAY)
    return res


def overweight(margin: int) -> bool:
    return Weight() >= MaxWeight() - margin


def handle_overweight(boat: dict) -> bool:
    if not overweight(WEIGHT_MARGIN):
        return True

    while overweight(WEIGHT_MARGIN):
        log(f"Dropping excessive ingots: {Weight()}/{MaxWeight()}")
        FindTypeEx(INGOT, 0x07DF, Backpack())
        drop_here(FindItem(), quantity=10)

    log("Weight limit reached, heading to the boat")
    if not move(boat["outside"][0], boat["outside"][1], 0):
        log("Failed to reach the boat")
        return False

    return unload_to_boat(boat)


def unload_to_boat(boat: dict) -> bool:
    if not move(boat["outside"][0], boat["outside"][1], 0):
        log("Failed to reach outside of the boat")
        return False

    if not enter_boat(*boat["inside"], boat["plank"]):
        log("Failed to enter the boat")
        return False

    while FindType(INGOT):
        stack_on_ground(INGOT, GetColor(FindItem()))

    hungry(1, Ground())
    log("Unloaded all ingots to the boat")

    if not exit_boat(*boat["outside"], boat["plank"]):
        log("Failed to exit the boat")
        return False

    return True


def run(config: dict) -> None:
    for point in config["points"]:
        if not move(*point):
            log(f"Failed to reach point {point}")
            continue

        for tile in find_tiles(CAVE_TILES, 7):
            handle_death()

            if not ensure_equipped(PICKAXE, RhandLayer()):
                log("No pickaxes to continue mining")
                exit(1)

            if config["smelt"]["enabled"] and overweight(SMELT_MARGIN):
                if not smelt(config["smelt"]):
                    log("Failed to smelt ore")
                    exit(1)

            if not handle_overweight(config["boat"]):
                log("Failed to handle overweight situation")
                exit(1)

            arms_lore(DAGGER)

            if not move(tile[1], tile[2]):
                log(f"Failed to reach tile {tile}, moving to next one")
                continue

            if not harvest(tile):
                log(f"Failed to harvest {tile}, moving to next one")
                continue

            grab_ore()


def grab_ore():
    while FindType(ORE, Ground()):
        if overweight(GRAB_MARGIN):
            log("Overweight, cannot grab more ore")
            return

        Grab(FindItem(), 10)
        Wait(GLOBAL_DELAY)
        log("Grabbed ore from ground")


def smelt(config: dict) -> bool:
    if not move(*config["point"], 0):
        log("Failed to reach smelting point")
        return False

    while FindType(ORE, Backpack()):
        UseObject(FindItem())
        if not WaitForTarget(GLOBAL_DELAY):
            log("Failed to get target for smelting")

        WaitTargetObject(config["forge"])
        Wait(GLOBAL_DELAY)
    log("Smelted ore into ingots")
    return True


if __name__ == "__main__":
    init()

    config = get_character_config()

    if not move(*config["starting_point"], accuracy=0):
        log("Failed to reach starting point")
        exit(1)

    while True:
        run(config)
