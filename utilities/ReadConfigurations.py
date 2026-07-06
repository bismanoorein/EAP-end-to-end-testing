from configparser import ConfigParser
from pathlib import Path


CONFIG_FILE = Path(__file__).resolve().parents[1] / "Configurations" / "config.ini"


def read_configuration(category, key):
    config = ConfigParser()
    config.read(CONFIG_FILE)
    return config.get(category, key)
