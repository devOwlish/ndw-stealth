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
from helpers.items import ensure_equipped, stack_on_ground, statistics_from_container
from helpers.types import SAND_TILES, PICKAXE, SAND, SULPHUR, DAGGER, TINKER_TOOL
from helpers.skills import arms_lore
from helpers.craft import tinker_item
from helpers.boat import enter_boat, exit_boat
from datetime import timedelta


NEXT_TILE_MESSAGES = [
    "too far",
    "You stop",
    "reach that",
    "does not seem to exist",
    "not enough",
    "no sand",
    "must wait",
    "together",
    "cannot",
    "broke"
]

JOURNAL_TIMEOUT_MS = 5 * 60 * 1000
WEIGHT_MARGIN = 40
TOOLS_TO_KEEP = 3


def get_max_weight() -> int:
    if MaxWeight() > 400:
        return 400

    return MaxWeight()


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
    return res


def overweight() -> bool:
    return Weight() >= get_max_weight() - WEIGHT_MARGIN


def handle_overweight(boat: dict) -> bool:
    if not overweight():
        return True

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

    while FindType(SAND):
        stack_on_ground(SAND, GetColor(FindItem()))
    if FindType(SULPHUR):
        stack_on_ground(SULPHUR, GetColor(FindItem()))

    SetFindDistance(3)
    hungry(1, Ground())

    if not restock(TINKER_TOOL):
        log("Failed to restock tinker tools")
        return False

    if not restock(PICKAXE):
        log("Failed to restock pickaxes")
        return False

    statistics_from_container(SAND, Ground())
    log("Unloaded all ore to the boat")

    if not exit_boat(*boat["outside"], boat["plank"]):
        log("Failed to exit the boat")
        return False

    return True


def restock(type: int) -> bool:
    count = Count(type)
    if count >= TOOLS_TO_KEEP:
        return True

    log(f"Restocking {type}, current count: {count}")
    for _ in range(TOOLS_TO_KEEP - count):
        tinker_item(type)
        Wait(GLOBAL_DELAY)

    return True


def run(config: dict) -> None:
    lore_time = GetNow()

    for point in config["points"]:
        if not move(*point):
            log(f"Failed to reach point {point}")
            continue

        for tile in find_tiles(SAND_TILES, 5):
            handle_death()

            if not ensure_equipped(PICKAXE, RhandLayer()):
                log("No pickaxes to continue mining")
                exit(1)

            if not handle_overweight(config["boat"]):
                log("Failed to handle overweight situation")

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
    log(
        t=GetLandTilesArray(GetX(Self()), GetY(Self()), GetX(
            Self())+1, GetY(Self())+1, WorldNum(), [23])

        log(f"Tiles: {t}")
    )
    exit(1)
    init()

    config = get_character_config()

    if not move(*config["starting_point"], accuracy=0):
        log("Failed to reach starting point")

    while True:
        run(config)
