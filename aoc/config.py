from configparser import ConfigParser
from pathlib import Path
from textwrap import dedent
from typing import TypedDict

cfg = ConfigParser()
cfg.read("settings.ini")

LINK = "https://adventofcode.com/{year}/day/{day}"

ROOT_DIR = Path(cfg["defaults"]["root"])
DATA_DIR = Path(cfg["defaults"]["data"])

INPUT_DIR = cfg["defaults"]["inputs"]
READMES_DIR = cfg["defaults"]["readmes"]
TEST_DIR = Path(cfg["paths"]["test"])

TEST_FILE = cfg["files"]["test_file"]
README_FILE = cfg["files"]["readme"]

PUZZLE_FILE = ROOT_DIR / "{year}" / "day_{day:02}.py"
README_PATH = ROOT_DIR / "{year}" / README_FILE

INPUT_FILE = DATA_DIR / "{year}" / INPUT_DIR / "{day:02}.in"
PUZZLE_README = DATA_DIR / "{year}" / READMES_DIR / "{day:02}.md"

MODULE_PATH = "{year}.day_{day:02}"

README_UPDATE = "- [Day {day:02}: {title}]({link}) ([view solution](day_{day:02}.py))\n"

BODY = dedent("""\
def _parse(data):
    return


def part_one(data):
    data = _parse(data)
    return


def part_two(data):
    data = _parse(data)
    return
""")


class PuzzleConfig(TypedDict):
    input: str
    puzzle: str
    puzzle_readme: str
    readme_path: str
    readme_update: str


def load_config(year: int, day: int, title: str = "") -> PuzzleConfig:
    return {
        "input": str(INPUT_FILE).format(year=year, day=day),
        "puzzle": str(PUZZLE_FILE).format(year=year, day=day),
        "puzzle_readme": str(PUZZLE_README).format(year=year, day=day),
        "readme_path": str(README_PATH).format(year=year),
        "readme_update": README_UPDATE.format(
            day=day, title=title, link=LINK.format(year=year, day=day)
        ),
    }
