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

CHEST = 0x13BF
LEGGINGS = 0x13BE
HELMET = 0x13BB
HEALING_THRESHOLD = 10


def every(seconds: int = 0, minutes: int = 0):
    interval = timedelta(
        seconds=seconds or 0,
        minutes=minutes or 0
    )

    def decorator(fn):
        last_run = None

        def wrapper(*args, **kwargs):
            nonlocal last_run
            now = datetime.now()

            if last_run is None or now - last_run > interval:
                fn(*args, **kwargs)
                last_run = now

        return wrapper
    return decorator


@every(seconds=12)
def do_anatomy():
    if IsObjectExists(config["target"]):
        Attack(config["target"]),
        cancel_targets(),
        WaitTargetObject(config["target"]),
        UseSkill("Anatomy"),


@every(minutes=10)
def do_hungry():
    hungry(1, Ground())


def ensure_item_from_chest(item, chest: int) -> bool:
    if not FindType(item, Backpack()):
        UseObject(chest)
        Wait(500)

        if not FindType(item, chest):
            log(f"No {hex(item)} found in the chest")
            return False

        log(f"There are {FindCount()} {GetTooltip(FindItem())} left")
        Grab(FindType(item, chest), 1)
        Wait(500)

    return True


def heal():
    if GetHP(Self()) < GetMaxHP(Self()):
        started = GetNow()
        cancel_targets()

        WaitTargetSelf()
        UseType(BANDAGE, 0xFFFF)
        WaitJournalLine(
            started, "You fail|could not|the poison|full|You have healed|cured", 5 * GLOBAL_DELAY)


if __name__ == "__main__":
    SetFindDistance(2)
    init()
    config = get_character_config()

    for chest in [config["armor_chest"], config["weapon_chest"]]:
        if not IsObjectExists(chest):
            log("No chest found")
            move(*config["escape_point"], 0)
            exit(1)

    move(*config["starting_point"], 0)
    do_anatomy()
    do_hungry()
    while not Dead():

        ensure_item_from_ground(BANDAGE, 100, 100)

        for item in [config["weapon"], config["shield"]]:
            ensure_item_from_chest(item, config["weapon_chest"])

        for item in [HELMET, CHEST, LEGGINGS]:
            ensure_item_from_chest(item, config["armor_chest"])

        ensure_equipped(HELMET, HatLayer())
        ensure_equipped(CHEST, TorsoLayer())
        ensure_equipped(LEGGINGS, layer=PantsLayer())
        if not config["wrestling"]:
            ensure_equipped(config["weapon"], RhandLayer())
        ensure_equipped(config["shield"], LhandLayer())

        current_hp = GetHP(Self())
        max_hp = GetMaxHP(Self())

        if current_hp < max_hp/100 * 50:
            log(f"HP below 50% ({current_hp}/{max_hp}), retreating to heal")
            move(*config["escape_point"], 0)
            heal()
            move(*config["starting_point"], 0)
        elif current_hp < max_hp - HEALING_THRESHOLD:
            heal()

        Wait(500)

    while Dead():
        SetWarMode(True)
        log("You are dead, waiting to respawn")
        WaitGump(1)
        UOSay(".fogivethee")
        Wait(5000)
