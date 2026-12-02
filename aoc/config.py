from configparser import ConfigParser
from pathlib import Path
from textwrap import dedent
from typing import TypedDict

cfg = ConfigParser()
cfg.read("settings.ini")

ROOT_DIR = Path(cfg["defaults"]["root"])
DATA_DIR = Path(cfg["defaults"]["data"])

INPUT_DIR = cfg["defaults"]["inputs"]
READMES_DIR = cfg["defaults"]["readmes"]
TEST_DIR = Path(cfg["paths"]["test"])

TEST_FILE = cfg["files"]["test_file"]
README_FILE = cfg["files"]["readme"]

INPUT_FILE = ROOT_DIR / "{year}" / INPUT_DIR / "{day:02}.in"
PUZZLE_FILE = ROOT_DIR / "{year}" / "day_{day:02}.py"
README_PATH = ROOT_DIR / "{year}" / README_FILE
PUZZLE_README = ROOT_DIR / "{year}" / READMES_DIR / "{day:02}.md"

MODULE_PATH = "{year}.day_{day:02}"

README_UPDATE = (
    "- [Day {day:02}: ](readmes/{day:02}.md) ([view solution](day_{day:02}.py))"
)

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


def load_config(year: int, day: int) -> PuzzleConfig:
    return {
        "input": str(INPUT_FILE).format(year=year, day=day),
        "puzzle": str(PUZZLE_FILE).format(year=year, day=day),
        "puzzle_readme": str(PUZZLE_README).format(year=year, day=day),
        "readme_path": str(README_PATH).format(year=year),
        "readme_update": README_UPDATE.format(day=day),
    }
