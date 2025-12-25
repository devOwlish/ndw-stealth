import asyncio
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
from datetime import timedelta

CHEST = 0x13BF
LEGGINGS = 0x13BE
HELMET = 0x13BB
HEALING_THRESHOLD = 10


def hp_percentage(percent: int) -> float:
    return GetMaxHP(Self()) / 100 * percent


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
            started, "You fail|could not|the poison|full|You have healed|cured", max_wait_ms=2 * GLOBAL_DELAY)


async def totem_heal():
    while True:
        print(f"async {GetHP(Self())}/{GetMaxHP(Self())} | {hp_percentage(50)}")
        if GetHP(Self()) <= hp_percentage(50):
            log("HP below 50%, using totem to heal")
            UOSay("heal")
            await asyncio.sleep(10)
        await asyncio.sleep(1)


async def run():
    SetFindDistance(2)
    init()
    config = get_character_config()

    for chest in [config["armor_chest"], config["weapon_chest"]]:
        if not IsObjectExists(chest):
            log("No chest found")
            move(*config["escape_point"], 0)
            exit(1)

    last_eat = GetNow()
    anatomy = GetNow()
    move(*config["starting_point"], 0)
    asyncio.asyncio.create_task(totem_heal())

    while True:
        log("sync")
        while not Dead():
            if GetNow() - last_eat > timedelta(minutes=10):
                hungry(1, Ground())
                last_eat = GetNow()

            if GetNow() - anatomy > timedelta(seconds=12):
                if IsObjectExists(config["target"]):
                    Attack(config["target"])
                    cancel_targets()
                    WaitTargetObject(config["target"])
                    UseSkill("Anatomy")
                    Wait(delay_ms=2000)
                anatomy = GetNow()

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

            if current_hp < hp_percentage(80):
                log(f"HP below 50% ({current_hp}/{max_hp}), retreating to heal")
                move(*config["escape_point"], 0)
                heal()
                move(*config["starting_point"], 0)
            elif current_hp < max_hp - HEALING_THRESHOLD:
                heal()

            await asyncio.sleep(1)

        while Dead():
            SetWarMode(True)
            log("You are dead, waiting to respawn")
            WaitGump(1)
            UOSay(".fogivethee")
            await asyncio.sleep(5)

if __name__ == "__main__":
    asyncio.run(run())
