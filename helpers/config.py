from .general import log, disconnect
import yaml
from py_stealth import CharName
import inspect
from pathlib import Path


def get_character_config() -> object:
    print(CharName())
    character_name = CharName().split()[0]
    caller = Path(inspect.stack()[1].filename).resolve()
    caller_path = caller.parent
    script_filename = caller.stem

    config_filename = Path.joinpath(
        caller_path, "config", f"{character_name}_{script_filename}.yaml")

    log(f"Loading {config_filename}...")

    if not config_filename.exists():
        log(f"Character config not found")
        disconnect()

    with open(config_filename, "r") as config_file:
        try:
            config = yaml.safe_load(config_file)
            log(f"Config file successfully loaded!")
            print(config)
            return config
        except yaml.YAMLError as _exception:
            log(f"Exception during config parsing: {_exception}")
            disconnect()
