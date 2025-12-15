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
from helpers.items import ensure_equipped, stack_on_ground, drop_here, statistics_from_container
from helpers.types import CAVE_TILES, PICKAXE, ORE, DAGGER, INGOT, TINKER_TOOL
from helpers.skills import arms_lore
from helpers.craft import tinker_item, TINKER_TOOLS_GUMP_BUTTON, PICKAXE_GUMP_BUTTON
from helpers.boat import enter_boat, exit_boat


NEXT_TILE_MESSAGES = [
    "too far",
    "You stop",
    "reach that",
    "does not seem to exist",
    "not enough",
    "no more ore",
    "together",
    "cannot",
    "broke"
]

JOURNAL_TIMEOUT_MS = 10 * 60 * 1000
WEIGHT_MARGIN = 40
SMELT_MARGIN = 60
GRAB_MARGIN = 20
TOOLS_TO_KEEP = 3


def harvest(tile: tuple[int, int, int, int]) -> bool:
    log(f"Harvesting tile at {tile}")

    started = GetNow()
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


def drop_ore():
    while overweight(WEIGHT_MARGIN):
        for type in [ORE, INGOT]:
            log(f"Dropping excessive {hex(type)}s: {Weight()}/{MaxWeight()}")
            FindTypeEx(type, 0x07DF, Backpack())
            drop_here(FindItem(), quantity=10)


def handle_overweight(boat: dict) -> bool:
    if not overweight(WEIGHT_MARGIN):
        return True

    drop_ore()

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

    if not restock(TINKER_TOOL, TINKER_TOOLS_GUMP_BUTTON):
        log("Failed to restock tinker tools")
        return False

    if not restock(PICKAXE, PICKAXE_GUMP_BUTTON):
        log("Failed to restock pickaxes")
        return False

    statistics_from_container(INGOT, Ground())
    log("Unloaded all ingots to the boat")

    if not exit_boat(*boat["outside"], boat["plank"]):
        log("Failed to exit the boat")
        return False

    return True


def restock(type, gump_button: int) -> bool:
    count = Count(type)
    if count >= TOOLS_TO_KEEP:
        return True

    log(f"Restocking {type}, current count: {count}")
    for _ in range(TOOLS_TO_KEEP - count):
        tinker_item(gump_button)
        Wait(GLOBAL_DELAY)

    return True


def run(config: dict) -> None:
    for point in config["points"]:
        if not move(*point):
            log(f"Failed to reach point {point}")
            continue

        for tile in find_tiles(CAVE_TILES, 5):
            drop_ore()
            handle_death()

            if not ensure_equipped(PICKAXE, RhandLayer()):
                log("No pickaxes to continue mining")
                exit(1)

            if config["smelt"]["enabled"] and overweight(SMELT_MARGIN):
                if not smelt(config["smelt"]):
                    log("Failed to smelt ore")

            if not handle_overweight(config["boat"]):
                log("Failed to handle overweight situation")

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
        item = FindItem()

        if overweight(GRAB_MARGIN):
            log("Overweight, cannot grab more ore")
            return

        if GetColor(item) == 0x05D7:
            log("Found ore of unexpected color, skipping")
            Ignore(item)
            continue

        if IsObjectExists(item):
            Grab(item, 10)
            Wait(GLOBAL_DELAY)
            log("Grabbed ore from ground")


def smelt(config: dict) -> bool:
    if not move(*config["point"], 0):
        log("Failed to reach smelting point")
        return False

    while FindType(ORE, Backpack()):
        UseObject(FindItem())
        WaitForTarget(2 * GLOBAL_DELAY)
        WaitTargetObject(config["forge"])
        Wait(GLOBAL_DELAY)
    log("Smelted ore into ingots")

    while Weight() < MaxWeight() - WEIGHT_MARGIN:
        if not FindType(INGOT, Ground()):
            break

        Grab(FindItem(), 10)
        Wait(GLOBAL_DELAY)
        log("Grabbed ingots from ground")

    return True


if __name__ == "__main__":
    init()

    config = get_character_config()

    if not move(*config["starting_point"], accuracy=0):
        log("Failed to reach starting point")

    while True:
        run(config)
