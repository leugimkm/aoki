from configparser import ConfigParser
from pathlib import Path
from textwrap import dedent

Result = str | int

SETTINGS = Path(__file__).resolve().parents[2] / "settings.ini"
parser = ConfigParser()
parser.read(SETTINGS if SETTINGS.exists() else "settings.ini", encoding="utf-8")

OLD_START_YEAR = parser.getint("cli", "old_start_year", fallback=2015)
OLD_MAX_DAY = parser.getint("cli", "old_max_day", fallback=25)
START_YEAR = parser.getint("cli", "start_year", fallback=2025)
MAX_DAY = parser.getint("cli", "max_day", fallback=12)
USER_AGENT = parser.get("client", "user_agent", fallback="github.com/leugimkm/aoc")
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
MODULE_PATH = "{year}.day_{day:02}"
TEMPLATE = dedent("""\
def _parse(data):
    return


def part_one(data):
    data = _parse(data)


def part_two(data):
    data = _parse(data)
""")
README_ENTRY = "- [Day {day:02}: {title}]({link}) ([view solution](day_{day:02}.py))\n"


def get_url(year: int | str, day: int) -> str:
    return f"https://adventofcode.com/{year}/day/{day}"

def input_file(year: int | str, day: int) -> Path:
    return DATA_DIR / str(year) / INPUTS_DIR / f"{day:02}.in"
