# main.py

"""
An application for <app_title>.
"""

import sys

from dotenv import load_dotenv

from <app_name> import __app_name__, __version__
from <app_name>.module_caller import ModuleCaller

load_dotenv()


PARSER_ARGS = (
    ("module", "Module to load"),
    ("project", "Project name"),
    ("secondary", "Secondary argument"),
)


def main() -> None:
    if PARSER_ARGS and len(sys.argv) > 1:
        args = ModuleCaller.create_parser(PARSER_ARGS)
        if args.module:
            ModuleCaller(args)
        else:
            print("No module specified")
            input("Press enter to continue...")
            sys.exit(1)
    print("Quitting main() ... ")


if __name__ == "__main__":
    if "--version" in sys.argv:
        print(f"{__app_name__}. Version: {__version__}")
        sys.exit(0)
    main()
