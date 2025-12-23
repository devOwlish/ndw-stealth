from py_stealth import *
from helpers.general import (
    log,
    cancel_targets,
    move,
    init,
    hungry,
    GLOBAL_DELAY
)
from helpers.config import get_character_config
from helpers.items import ensure_equipped, ensure_item_from_ground
from helpers.types import BANDAGE
from datetime import datetime, timedelta


def verify_requirements(chest, weapon, shield: int) -> bool:
    if not IsObjectExists(chest):
        log("No chest found to get items from")
        return False

    log("Check found")
    UseObject(chest)
    Wait(500)

    if not FindType(BANDAGE, Ground()) or FindFullQuantity() < 100:
        log("No bandages found on the ground")
        return False

    log(f"Bandages found: {FindFullQuantity()}")

    for item in [weapon, shield]:
        if not FindType(item, chest):
            log(f"No {hex(item)} found in the chest")
            return False
        log(f"{FindCount()} {GetTooltip(FindItem())} found in the chest")
    return True


def ensure_item_from_chest(item, chest: int) -> bool:
    if not FindType(item, chest):
        log(f"There are {FindCount()} {GetTooltip(FindItem())} left")
        Grab(FindType(item, chest), 1)
        Wait(500)


def heal(escape_x, escape_y: int):
    if GetHP(Self()) < GetMaxHP(Self()):
        started = GetNow()
        cancel_targets()
        UseType(BANDAGE, 0xFFFF)
        if WaitForTarget(GLOBAL_DELAY):
            WaitTargetSelf()
            WaitJournalLine(
                started, "You fail|could not|the poison|full|You have healed|cured", 5 * GLOBAL_DELAY)


if __name__ == "__main__":
    SetFindDistance(2)
    init()
    config = get_character_config()
    last_eat = datetime.now()
    move(*config["starting_point"], 0)
    while not Dead():
        if datetime.now() - last_eat > timedelta(minutes=10):
            hungry(1, Ground())
            last_eat = datetime.now()

        if not verify_requirements(
            chest=config["chest"],
            weapon=config["weapon"],
            shield=config["shield"],
        ):
            log("Requirements not met, exiting")
            move(*config["escape_point"], 0)
            exit(1)

        ensure_item_from_ground(BANDAGE, 100)
        for item in [config["weapon"], config["shield"]]:
            ensure_item_from_chest(item, config["chest"])

        ensure_equipped(config["weapon"], RhandLayer())
        ensure_equipped(config["shield"], LhandLayer())
