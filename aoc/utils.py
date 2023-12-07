import importlib
import os
import sys
import urllib.request
from datetime import date
from textwrap import dedent
from typing import Any, List, Optional, Tuple, TypeVar, Union

Module = TypeVar("Module")
Data = List[str]
URL: str = "https://adventofcode.com/{}/day/{}/input"
DIR: str = "puzzles"
TEST_DIR: str = "tests"
MODULE_PATH: str = "{}.day_{:02}"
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


def get_year() -> int:
    return date.today().year


def get_day() -> int:
    return date.today().day


def get_date() -> Tuple[int, int]:
    return get_year(), get_day()


def get_dirnames(path: Optional[str] = DIR) -> List[Any]:
    return [dirs for dirs in os.listdir(os.path.join(path))]


def get_modules(
        year: str,
        days: int,
        dirname: Optional[str] = DIR,
    ) -> List[Module]:
    sys.path.append(os.path.join(os.path.dirname(__file__), "..", dirname))
    return [
        importlib.import_module(MODULE_PATH.format(year, day))
        for day in range(1, int(days)+1)
    ]


def get_input(year: int, day: int, session: str) -> str:
    req = urllib.request.Request(URL.format(year, day))
    req.add_header("Cookie", f"session={session}")
    try:
        with urllib.request.urlopen(req) as response:
            data = response.read().decode()
            return data
    except Exception as e:
        print(f"An error ocurred: {e}")
        return None


def number_of_files(dir_path: str) -> int:
    return sum(
        True for path in os.listdir(dir_path)
        if os.path.isfile(os.path.join(dir_path, path))
    )


def get_data(filename: str) -> Data:
    with open(filename) as f:
        return f.read().splitlines()


def get_test(year: Union[int, str]) -> Tuple[str, str]:
    return [tuple(s.split(", ")) for s in get_data(f"{TEST_DIR}/{year}.in")]


def create_file(filename: str, content: Optional[str] = BODY) -> None:
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
