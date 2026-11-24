# constants.py

"""Constants for <app_title>."""

from pathlib import Path

from platformdirs import user_config_dir, user_data_dir, user_state_dir
from psiutils.known_paths import resolve_path

from <app_name> import __app_name__, __author__

# General
HTML_DIR = resolve_path("html", __file__)
HELP_URI = ""

# Paths
CONFIG_PATH = Path(user_config_dir(__app_name__, __author__), "config.toml")
USER_DATA_DIR = Path(user_data_dir(__app_name__, __author__))
USER_DATA_DIR.mkdir(exist_ok=True)
USER_DATA_FILE = Path(USER_DATA_DIR, "data.json")
STATE_DIR = user_state_dir(__app_name__, __author__)
HOME = str(Path.home())

# Buttons and text
PSIUTILS_DIR = user_data_dir("psiutils", __author__)
