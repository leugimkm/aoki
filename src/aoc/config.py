from configparser import ConfigParser
from pathlib import Path
from textwrap import dedent
from typing import TypedDict

SETTINGS = Path(__file__).resolve().parents[2] / "settings.ini"

cfg = ConfigParser()
cfg.read(SETTINGS if SETTINGS.exists() else Path("settings.ini"), encoding="utf-8")

URL = "https://adventofcode.com/{year}/day/{day}"

USER_AGENT = cfg.get("defaults", "user_agent", fallback="github.com/leugimkm/aoc")
RATE_LIMIT = cfg.getint("client", "rate_limit", fallback=3)
RETRIES = cfg.getint("client", "retries", fallback=3)
TIMEOUT = cfg.getfloat("client", "timeout", fallback=15.0)
BACKOFF = cfg.getfloat("client", "backoff", fallback=1.0)

CLASSIC_START_YEAR = cfg.getint("cli", "classic_start_year", fallback=2015)
CLASSIC_MAX_DAY = cfg.getint("cli", "classic_max_day", fallback=25)
MODERN_START_YEAR = cfg.getint("cli", "modern_start_year", fallback=2025)
MODERN_MAX_DAY = cfg.getint("cli", "modern_max_day", fallback=12)

ROOT_DIR = Path(cfg.get("defaults", "root", fallback="puzzles"))
DATA_DIR = Path(cfg.get("defaults", "data", fallback="data"))

INPUTS_DIRNAME = Path(cfg.get("defaults", "inputs", fallback="inputs"))
READMES_DIRNAME = Path(cfg.get("defaults", "readmes", fallback="readmes"))
TESTS_DIRNAME = Path(cfg.get("defaults", "tests", fallback="tests"))

TESTS_DIR = DATA_DIR / TESTS_DIRNAME

TEST_FILE = cfg.get("files", "test_file", fallback="test.cover")
README_FILE = cfg.get("files", "readme", fallback="README.md")

PUZZLE_FILE = ROOT_DIR / "{year}" / "day_{day:02}.py"
README_PATH = ROOT_DIR / "{year}" / README_FILE

INPUT_FILE = DATA_DIR / "{year}" / INPUTS_DIRNAME / "{day:02}.in"
PUZZLE_README = DATA_DIR / "{year}" / READMES_DIRNAME / "{day:02}.md"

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

SolutionResult = str | int


class PuzzleConfig(TypedDict):
    input: str
    puzzle: str
    puzzle_readme: str
    readme_path: str
    readme_update: str


def max_days_for_year(year: int) -> int:
    return MODERN_MAX_DAY if year >= MODERN_START_YEAR else CLASSIC_MAX_DAY


def puzzle_url(year: int | str, day: int) -> str:
    return URL.format(year=year, day=day)


def input_path(year: int | str, day: int) -> str:
    return str(INPUT_FILE).format(year=year, day=day)


def load_config(year: int, day: int, title: str = "") -> PuzzleConfig:
    return {
        "input": input_path(year, day),
        "puzzle": str(PUZZLE_FILE).format(year=year, day=day),
        "puzzle_readme": str(PUZZLE_README).format(year=year, day=day),
        "readme_path": str(README_PATH).format(year=year),
        "readme_update": README_UPDATE.format(
            day=day, title=title, link=puzzle_url(year, day)
        ),
    }
