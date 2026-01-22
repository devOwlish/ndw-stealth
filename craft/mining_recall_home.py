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
from helpers.items import (
    ensure_equipped,
    stack_on_ground,
    ensure_item_from_ground,
    drop_here,
    statistics_from_container
)
from helpers.types import CAVE_TILES, PICKAXE, ORE, DAGGER, TINKER_TOOL, GATE_TRAVEL_SCROLL, BANDAGE
from helpers.colors import COPPER, STEEL, ANRA
from helpers.skills import arms_lore
from helpers.craft import tinker_item
from helpers.runebook import get_charges, recall, recharge_runebook
from datetime import timedelta

IGNORE_ORE_COLORS = [
    COPPER,
    0x0000,
    STEEL,
    ANRA
]

NEXT_TILE_MESSAGES = [
    "too far",
    "You stop",
    "reach that",
    "does not seem to exist",
    "not enough",
    "no more ore",
    "must wait",
    "together",
    "cannot",
    "broke"
]

JOURNAL_TIMEOUT_MS = 2 * 60 * 1000
WEIGHT_MARGIN = 40
TOOLS_TO_KEEP = 6


def get_max_weight() -> int:
    if MaxWeight() > 400:
        return 400

    return MaxWeight()


def heal():
    if GetHP(Self()) < GetMaxHP(Self()):
        started = GetNow()
        cancel_targets()

        WaitTargetSelf()
        UseType(BANDAGE, 0xFFFF)
        WaitJournalLine(
            started, "You fail|could not|the poison|full|You have healed|cured", max_wait_ms=10 * 1000)


def check_hostile() -> int:
    if FindNotoriety(0xFFFF, 6):
        log(f"Found hostile target: {GetName(FindItem())}")
        return FindItem()
    return []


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


def handle_overweight(
    unload_point: list[int],
        runes: dict,
        force: bool = False,
        bandages: bool = False
) -> bool:
    if not overweight() and not force:
        return True

    if COPPER not in IGNORE_ORE_COLORS:
        while overweight():
            log(f"Dropping excessive ore: {Weight()}/{get_max_weight()}")
            FindTypeEx(ORE, 0x07DF, Backpack())
            drop_here(FindItem(), quantity=10)

    log("Weight limit reached, heading to the home")
    if not recall(CharName(), runes["home"]):
        log("Failed to recall to the home")
        return False

    if not move(unload_point[0], unload_point[1], 0):
        log("Failed to reach the home")
        return False

    if not unload_to_home(bandages):
        log("Failed to unload to the home")
        return False

    if not recall(CharName(), runes["mine"]):
        log("Failed to recall to the mine")
        return False

    return True


def unload_to_home(bandages: bool = False) -> bool:
    SetFindDistance(2)
    hungry(1, Ground())

    while FindType(ORE):
        stack_on_ground(ORE, GetColor(FindItem()))

    if not restock(TINKER_TOOL, 2):
        log(message="Failed to restock tinker tools")
        return False

    if not restock(PICKAXE, TOOLS_TO_KEEP):
        log("Failed to restock pickaxes")
        return False

    ensure_item_from_ground(GATE_TRAVEL_SCROLL, 10)

    if bandages:
        ensure_item_from_ground(BANDAGE, 20)

    if get_charges(CharName()) < 10:
        recharge_runebook(CharName(), 10)

    statistics_from_container(ORE, Ground())

    log("Unloaded all ore to the home")

    return True


def restock(type: int, amount: int) -> bool:
    count = Count(type)
    if count >= amount:
        return True

    log(f"Restocking {type}, current count: {count}")
    for _ in range(amount - count):
        tinker_item(type)
        Wait(GLOBAL_DELAY)

    return True


def run(config: dict) -> None:
    lore_time = GetNow()

    for point in config["points"]:
        if not move(*point):
            log(f"Failed to reach point {point}")
            continue

        for tile in find_tiles(CAVE_TILES, 5):
            if not ensure_equipped(PICKAXE, RhandLayer()):
                log("No pickaxes to continue mining")
                handle_overweight(
                    config["home"]["unload"], config["runes"], True)

            if not handle_overweight(
                config["home"]["unload"],
                config["runes"],
                bandages=config["fight"]
            ):
                log("Failed to handle overweight situation")

            if GetNow() - lore_time > timedelta(seconds=10):
                lore_time = GetNow()
                arms_lore(DAGGER, 1000)

            if not move(tile[1], tile[2]):
                log(f"Failed to reach tile {tile}, moving to next one")
                continue

            if not harvest(tile):
                log(f"Failed to harvest {tile}, moving to next one")

            if (enemy := check_hostile()) and config["fight"]:
                log(f"Engaging hostile: {GetName(enemy)}")
                while IsObjectExists(enemy) and not Dead():
                    heal()
                    Attack(enemy)
                    Wait(1000)
            grab_ore()


def grab_ore():
    SetFindDistance(1)
    while FindType(ORE, Ground()):
        item = FindItem()

        if overweight():
            log("Overweight, cannot grab more ore")
            return

        if GetColor(item) in IGNORE_ORE_COLORS:
            log(f"Ignoring {GetTooltip(item)} with color {hex(GetColor(item))}")
            Ignore(item)
            continue

        if IsObjectExists(item):
            log(f"Grabbing {GetTooltip(item)} from ground")
            Grab(item, 10)
            Wait(100)


if __name__ == "__main__":
    init()

    config = get_character_config()
    log("Fight mode is " + ("enabled" if config.get("fight", False) else "disabled"))

    if not recall(CharName(), config["runes"]["mine"]):
        log("Failed to recall to the mine")
        exit(1)

    move(*config["points"][0], 0)

    while not Dead():
        run(config)

    if Dead():
        log("Character is dead, stopping the script")
        handle_death()
