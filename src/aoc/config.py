from configparser import ConfigParser
from dataclasses import dataclass
from pathlib import Path
from textwrap import dedent

SolutionResult = str | int

SETTINGS = Path(__file__).resolve().parents[2] / "settings.ini"

parser = ConfigParser()
parser.read(SETTINGS if SETTINGS.exists() else "settings.ini", encoding="utf-8")

AOC_URL = "https://adventofcode.com/{year}/day/{day}"

CLASSIC_START_YEAR = parser.getint("cli", "classic_start_year", fallback=2015)
CLASSIC_MAX_DAY = parser.getint("cli", "classic_max_day", fallback=25)
MODERN_START_YEAR = parser.getint("cli", "modern_start_year", fallback=2025)
MODERN_MAX_DAY = parser.getint("cli", "modern_max_day", fallback=12)

USER_AGENT = parser.get("defaults", "user_agent", fallback="github.com/leugimkm/aoc")
RATE_LIMIT = parser.getint("client", "rate_limit", fallback=3)
MAX_RETRIES = parser.getint("client", "retries", fallback=3)
REQUEST_TIMEOUT = parser.getfloat("client", "timeout", fallback=15.0)
BACKOFF_FACTOR = parser.getfloat("client", "backoff", fallback=1.0)

PUZZLES_DIR = Path(parser.get("defaults", "root", fallback="puzzles"))
DATA_DIR = Path(parser.get("defaults", "data", fallback="data"))

INPUTS_DIR = Path(parser.get("defaults", "inputs", fallback="inputs"))
READMES_DIR = Path(parser.get("defaults", "readmes", fallback="readmes"))
TESTS_DIR = Path(parser.get("defaults", "tests", fallback="tests"))

TEST_FILE = parser.get("files", "test_file", fallback="test.cover")
README_FILE = parser.get("files", "readme", fallback="README.md")

TESTS_DIR = DATA_DIR / TESTS_DIR
MODULE_PATH = "{year}.day_{day:02}"
SOLUTION_TEMPLATE = dedent("""\
def _parse(data):
    return


def part_one(data):
    data = _parse(data)
    return


def part_two(data):
    data = _parse(data)
    return
""")
README_ENTRY = "- [Day {day:02}: {title}]({link}) ([view solution](day_{day:02}.py))\n"


@dataclass(frozen=True, slots=True)
class PuzzleConfig:
    solution_file: Path
    solution_readme: Path
    readme_entry: str
    puzzle_input: Path
    puzzle_readme: Path
    puzzle_tests: Path


def max_days_for_year(year: int) -> int:
    return MODERN_MAX_DAY if year >= MODERN_START_YEAR else CLASSIC_MAX_DAY


def puzzle_url(year: int | str, day: int) -> str:
    return AOC_URL.format(year=year, day=day)


def puzzle_input(year: int | str, day: int) -> Path:
    return DATA_DIR / str(year) / INPUTS_DIR / f"{day:02}.in"


def get_puzzle_config(year: int, day: int, title: str = "") -> PuzzleConfig:
    return PuzzleConfig(
        solution_file=PUZZLES_DIR / str(year) / f"day_{day:02}.py",
        solution_readme=PUZZLES_DIR / str(year) / README_FILE,
        readme_entry=README_ENTRY.format(
            day=day, title=title, link=puzzle_url(year, day)
        ),
        puzzle_input=puzzle_input(year, day),
        puzzle_readme=DATA_DIR / str(year) / READMES_DIR / f"{day:02}.md",
        puzzle_tests=TESTS_DIR / f"{year}.in"
    )
