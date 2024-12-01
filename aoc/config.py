from configparser import ConfigParser
from textwrap import dedent

cfg = ConfigParser()
cfg.read("settings.ini")

ROOT_DIR: str = cfg["defaults"]["root"]
INPUT_DIR: str = cfg["defaults"]["inputs"]
READMES_DIR: str = cfg["defaults"]["readmes"]
TEST_DIR: str = cfg["paths"]["test"]
TEST_FILE: str = cfg["files"]["test_file"]
INPUT_FILE: str = ROOT_DIR + "/{}" + INPUT_DIR + "/{:02}.in"
PUZZLE_FILE: str = ROOT_DIR + "/{}/day_{:02}.py"
MODULE_PATH: str = "{}.day_{:02}"
README_PATH: str = ROOT_DIR + "/{}" + cfg["files"]["readme"]
PUZZLE_README: str = ROOT_DIR + "/{}" + READMES_DIR + "/{:02}.md"
README_UPDATE: str = "\
- [Day {:02}: ](readmes/{:02}.md) ([view solution](day_{:02}.py))\
"
BODY: str = dedent("""\


def _parse(data):
    return


def part_one(data):
    data = _parse(data)
    return


def part_two(data):
    data = _parse(data)
    return

"""
)


def load_config(year: int, day: int):
    return {
        "input": INPUT_FILE.format(year, day),
        "puzzle": PUZZLE_FILE.format(year, day),
        "puzzle_readme": PUZZLE_README.format(year, day),
        "readme_path": README_PATH.format(year),
        "readme_update": README_UPDATE.format(day, day, day)
    }
