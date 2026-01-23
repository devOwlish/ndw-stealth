from py_stealth import *
from helpers.config import get_character_config
from helpers.general import (
    log,
    cancel_targets,
    move,
    handle_death,
    init,
    wait_journal_line_callback,
    hungry,
    GLOBAL_DELAY
)
from helpers.gathering import find_tiles
from helpers.items import ensure_equipped, stack_on_ground, drop_here, statistics_from_container
from helpers.types import TREE_TILES, HATCHET, LOGS, DAGGER, TINKER_TOOL
from helpers.skills import arms_lore
from helpers.craft import tinker_item
from helpers.boat import enter_boat, exit_boat
from datetime import timedelta

TOOLS_TO_KEEP = 3

DROP = [
    0x0000
]

NEXT_TILE_MESSAGES = [
    "too far",
    "You stop",
    "reach that",
    "does not seem to exist",
    "not enough",
    "together",
    "cannot be used",
    "broke"
]
#
JOURNAL_TIMEOUT_MS = 10 * 60 * 1000
WEIGHT_MARGIN = 20


def get_max_weight() -> int:
    if MaxWeight() > 400:
        return 400

    return MaxWeight()


def drop_logs() -> None:
    if FindTypesArrayEx([LOGS], DROP, [Backpack()], False):
        log("Dropping unwanted items to reduce weight")
        DropHere(FindItem())
        Wait(1000)


def harvest(tile: tuple[int, int, int, int]) -> bool:
    log(f"Harvesting tile at {tile}")

    started = GetNow()
    cancel_targets()

    UseObject(ObjAtLayer(LhandLayer()))
    if not WaitForTarget(GLOBAL_DELAY):
        log("Failed to get target for")
        return False

    WaitTargetTile(*tile)
    return wait_journal_line_callback(
        started,
        "|".join(NEXT_TILE_MESSAGES),
        JOURNAL_TIMEOUT_MS,
        False,
        check_hostiles
    )


def handle_overweight(boat: dict) -> bool:
    threshold = get_max_weight()-WEIGHT_MARGIN

    if Weight() < threshold:
        return True

    # while Weight() >= threshold:
    #     log(f"Dropping excessive logs: {Weight()}/{MaxWeight()}")
    #     FindTypeEx(LOGS, 0x0000, Backpack())
    #     drop_here(FindItem(), quantity=10)

    log("Weight limit reached, heading to the boat")
    if not move(boat["outside"][0], boat["outside"][1], 0):
        log("Failed to reach the boat")
        return False

    return unload_to_boat(boat)


def restock(type: int) -> bool:
    count = Count(type)
    if count >= TOOLS_TO_KEEP:
        return True

    log(f"Restocking {type}, current count: {count}")
    for _ in range(TOOLS_TO_KEEP - count):
        tinker_item(type)
        Wait(GLOBAL_DELAY)

    return True


def unload_to_boat(boat: dict) -> bool:
    if not move(boat["outside"][0], boat["outside"][1], 0):
        log("Failed to reach outside of the boat")
        return False

    check_hostiles()
    if not enter_boat(*boat["inside"], boat["plank"]):
        log("Failed to enter the boat")
        return False

    while FindType(LOGS):
        stack_on_ground(LOGS, GetColor(FindItem()))

    hungry(1, Ground())
    statistics_from_container(LOGS, Ground())
    log("Unloaded all logs to the boat")

    if not restock(TINKER_TOOL):
        log("Failed to restock tinker tools")
        return False

    if not restock(HATCHET):
        log("Failed to restock pickaxes")
        return False

    if not exit_boat(*boat["outside"], boat["plank"]):
        log("Failed to exit the boat")
        return False
    check_hostiles()

    return True


def check_hostiles() -> None:
    SetFindDistance(30)
    if FindNotoriety(0xFFFF, 6):
        log(f"Found hostile target: {GetName(FindItem())}")
        UOSay(".guards")
    SetFindDistance(3)


def run(config: dict) -> None:
    lore_time = GetNow()
    for point in config["points"]:
        if not move(*point):
            log(f"Failed to reach point {point}")
            continue

        for tile in find_tiles(TREE_TILES, 20):
            check_hostiles()
            drop_logs()

            if not ensure_equipped(HATCHET):
                log("No hatchet to continue lumberjacking")
                exit(1)

            if not handle_overweight(config["boat"]):
                log("Failed to handle overweight situation")
                exit(1)

            if GetNow() - lore_time > timedelta(seconds=10):
                lore_time = GetNow()
                arms_lore(DAGGER, 1000)

            if not move(tile[1], tile[2]):
                log(f"Failed to reach tile {tile}, moving to next one")
                continue

            if not harvest(tile):
                log(f"Failed to harvest {tile}, moving to next one")
                continue


if __name__ == "__main__":
    init()

    config = get_character_config()

    if not move(*config["starting_point"], accuracy=0):
        log("Failed to reach starting point")
        exit(1)

    while not Dead():
        run(config)

    if Dead():
        log("Character is dead, stopping the script")
        handle_death()
