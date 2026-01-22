from py_stealth import *
from helpers.general import wait_journal_line_callback

if __name__ == "__main__":
    def myTest():
        print("Test function")

    while True:
        started = GetNow()
        print(wait_journal_line_callback(
            GetNow(), "Test journal line", 5000, False, myTest))
        Wait(2000)
