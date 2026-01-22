from datetime import datetime, timedelta
from py_stealth import (
    SetARStatus,
    SetPauseScriptOnDisconnectStatus,
    Disconnect,
    AddToSystemJournal,
    TargetPresent,
    CancelTarget,
    CancelWaitTarget,
    NewMoveXY,
    Wait,
    Dead,
    SetWarMode,
    GetStam,
    GetX,
    GetY,
    ClearSystemJournal,
    Self,
    LineName,
    Connected,
    GetNow,
    UOSay,
    InJournalBetweenTimes,
    UseObject,
    SetMoveThroughNPC,
    SetMoveCheckStamina,
    FindType,
    GetStam,
    FindCount
)
from .types import COOKED_STEAK
import inspect

GLOBAL_DELAY: int = 2000


def disconnect() -> None:
    SetARStatus(False)
    Disconnect()
    log("Disconnected")
    exit(1)


def log(message: str) -> None:
    AddToSystemJournal(
        f"({inspect.stack()[1].function}) {message}")


def cancel_targets() -> None:
    if TargetPresent():
        CancelTarget()
        Wait(GLOBAL_DELAY)
    CancelWaitTarget()


def move(x, y: int, accuracy: int = 1, wait_stamina: bool = True) -> bool:
    if GetX(Self()) == x and GetY(Self()) == y:
        log(f"Already at {x}, {y}")
        return True

    while not Dead() and GetStam(Self()) < 20 and wait_stamina:
        Wait(GLOBAL_DELAY)
        log(f"Waiting to recover stamina before moving: {GetStam(Self())}/20")

    return NewMoveXY(x, y, True, accuracy, True)


def handle_death():
    if not Dead():
        return

    log("You are dead, pausing script")

    SetWarMode(True)
    SetARStatus(False)
    Disconnect()
    exit(1)


def init():
    ClearSystemJournal()
    SetARStatus(True)
    SetPauseScriptOnDisconnectStatus(True)
    SetWarMode(False)
    SetMoveThroughNPC(True)
    SetMoveCheckStamina(False)


def hungry(needed_level: int, container: int) -> None:
    if not Connected():
        return

    if not (0 <= needed_level <= 10):
        return

    hunger_msgs = [
        'You are absolutely stuffed!',
        'You are stuffed',
        'hungry at all',
        'You are a little hungry',
        'You are somewhat hungry',
        'You are REALLY hungry',
        'Your stomash hurts',
        'Your stomash hurts and you feel dizzy',
        'You are starving',
        'You are almost dying of hunger',
        'You are DYING of hunger...'
    ]

    time_say_hungry = GetNow()
    UOSay('.hungry')
    Wait(GLOBAL_DELAY)

    current_level = None

    for _ in range(100):
        for level, text in enumerate(hunger_msgs):
            if InJournalBetweenTimes(text, time_say_hungry, GetNow()) >= 0:
                current_level = level
                break
        if current_level is not None:
            break
        Wait(GLOBAL_DELAY / 5)

    if current_level is None:
        AddToSystemJournal(
            'Error with Hungry: Lag? Connection error? Something else?')
        return

    difference = current_level - needed_level
    FindType(COOKED_STEAK, container)

    if difference > 0 and FindCount() > 0:
        for _ in range(difference):
            food_id = FindType(COOKED_STEAK, container)
            if food_id:
                UseObject(food_id)
            Wait(GLOBAL_DELAY)

    if FindType(COOKED_STEAK, container) == 0:
        AddToSystemJournal('No Food')


def wait_journal_line_callback(
    start_time: datetime,
        text: str,
        max_wait_ms: int,
        check_system: bool,
        callback: callable
) -> bool:
    if max_wait_ms:
        stop_time = start_time + timedelta(milliseconds=max_wait_ms)
    else:
        stop_time = datetime.max

    while datetime.now() <= stop_time:
        if InJournalBetweenTimes(text, start_time, stop_time) >= 0:
            if not check_system or LineName() == 'System':
                return True
        callback()
        Wait(10)
    return False
