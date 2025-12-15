from .general import log, GLOBAL_DELAY, move
from py_stealth import (
    UseObject,
    Wait,
    CalcDir,
    GetX,
    GetY,
    Self,
    Step
)

BOAT_ATTEMPTS = 50


def enter_boat(x, y, plank: int) -> bool:
    attempt = 0
    while not move(x, y):
        attempt += 1
        log(f"Trying to enter boat, attempt {attempt}")
        for _ in range(2):
            UseObject(plank)
            Wait(GLOBAL_DELAY/2)

        if attempt >= BOAT_ATTEMPTS:
            log("Failed to enter boat after multiple attempts")
            return False

    log("Entered boat successfully")
    return True


def exit_boat(x, y, plank: int) -> bool:
    attempt = 0
    while not move(x, y):
        UseObject(plank)
        Wait(1000)
        for _ in range(2):
            Step(CalcDir(
                GetX(Self()),
                GetY(Self()),
                x,
                y
            ), False)
            Wait(200)

        attempt += 1
        log(f"Trying to exit boat, attempt {attempt}")

        if attempt >= BOAT_ATTEMPTS:
            log("Failed to exit boat after multiple attempts")
            return False

    log("Exited boat successfully")
    return True
