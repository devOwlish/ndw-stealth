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
    Drop,
    GetX,
    GetY,
    GetZ,
    ClearSystemJournal,
    Self
)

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


def drop_here(item_id: int, quantity: int = 1) -> None:
    Drop(item_id, quantity, GetX(Self()), GetY(Self()), GetZ(Self()))
    Wait(delay_ms=GLOBAL_DELAY)


def move(x, y: int, accuracy: int = 1) -> bool:
    if GetX(Self()) == x and GetY(Self()) == y:
        log(f"Already at {x}, {y}")
        return True

    res = NewMoveXY(x, y, True, accuracy, True)
    Wait(GLOBAL_DELAY)
    return res


def handle_death():
    if not Dead():
        return

    log("You are dead, pausing script")

    SetWarMode(True)
    while Dead() or GetStam() < 20:
        Wait(GLOBAL_DELAY)

    SetWarMode(False)
    log("You are alive, resuming script")


def init():
    ClearSystemJournal()
    SetARStatus(True)
    SetPauseScriptOnDisconnectStatus(False)
    SetWarMode(False)
