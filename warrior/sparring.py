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


if __name__ == "__main__":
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
    # StartScript()
    move(*config["starting_point"], 0, False)
    anatomy_target = config.get("anatomy_target", config["target"])
    log(f"Anatomy target: {GetName(anatomy_target)}")

    while not Dead():
        if len(GetBuffBarInfo()) < 1 and config["cast"]:
            log("No buffs detected, reapplying")
            UOSay("cast")
            Wait(delay_ms=2000)

        if GetNow() - last_eat > timedelta(minutes=5):
            hungry(1, Ground())
            last_eat = GetNow()

        if GetNow() - anatomy > timedelta(seconds=12):
            if IsObjectExists(config["target"]):
                Attack(config["target"])
                cancel_targets()
                WaitTargetObject(anatomy_target)
                UseSkill("Anatomy")
                Wait(delay_ms=2000)
            anatomy = GetNow()

        ensure_item_from_ground(BANDAGE, 100, 100)

        for item in [config["weapon"], config["shield"]]:
            ensure_item_from_chest(item, config["weapon_chest"])

        for item in [HELMET, CHEST, LEGGINGS]:
            ensure_item_from_chest(item, config["armor_chest"])

        if config["armor"]:
            ensure_equipped(HELMET, HatLayer())
            ensure_equipped(CHEST, TorsoLayer())
            ensure_equipped(LEGGINGS, layer=PantsLayer())
            ensure_equipped(config["shield"], LhandLayer())

        if not config["wrestling"]:
            ensure_equipped(config["weapon"], RhandLayer())

        current_hp = GetHP(Self())
        max_hp = GetMaxHP(Self())

        if GetHP(config["target"]) < 600:
            log(f"Target is below 50% HP{GetHP(config["target"])}, retreating")
            move(*config["escape_point"], 0, False)
            while (GetHP(config["target"]) < 600 and not Dead()):
                Wait(1000)
            move(*config["starting_point"], 0, False)

        if current_hp < max_hp/100 * 50:
            heal()
            log(f"HP below 50% ({current_hp}/{max_hp}), retreating to heal")
            move(*config["escape_point"], 0, False)

            while GetHP(Self()) < GetMaxHP(Self()):
                heal()

            move(*config["starting_point"], 0, False)

        if current_hp < max_hp - HEALING_THRESHOLD:
            heal()

        Wait(1000)

    if Dead():
        SetWarMode(True)
        UOSay(".fogivethee")
        Wait(5000)
        SetARStatus(False)
        Disconnect()
        exit(1)
