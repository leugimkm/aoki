import importlib
import os
import sys
import urllib.request
from datetime import date
from textwrap import dedent

URL = "https://adventofcode.com/{}/day/{}/input"
DIR = "puzzles"
TEST_DIR = "tests"
BODY = dedent("""\


def _parse_data(data):
    return


def part_one(data):
    data = _parse_data(data)
    return


def part_two(data):
    data = _parse_data(data)
    return

"""
)


def get_year() -> int:
    return date.today().year


def get_day() -> int:
    return date.today().day


def get_date():
    return str(get_year()), get_day()


def get_dirnames(path: str = DIR):
    return [dirs for dirs in os.listdir(os.path.join(path))]


def get_modules(year: str, days: int):
    sys.path.append(os.path.join(os.path.dirname(__file__), "..", DIR))
    return [
        importlib.import_module(f"{year}.day_{day:02}")
        for day in range(1, int(days)+1)
    ]


def get_input(year, day):
    req = urllib.request.Request(URL.format(year, day))
    return urllib.request.urlopen(req).read().decode()


def number_of_files(dir_path):
    return sum(
        True for path in os.listdir(dir_path)
        if os.path.isfile(os.path.join(dir_path, path))
    )


def get_data(filename: str):
    with open(filename) as f:
        return f.read().splitlines()


def get_test(year: str):
    return [tuple(s.split(", ")) for s in get_data(f"{TEST_DIR}/{year}.in")]


def create_file(filename: str, content = BODY):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
