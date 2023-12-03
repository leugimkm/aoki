import datetime
import importlib
import os
import sys
import urllib

URL = "https://adventofcode.com/{}/day/{}/input"
DIR = "puzzles"


def _go_up(dirname: str = DIR) -> None:
    sys.path.append(os.path.join(os.path.dirname(__file__), "..", dirname))


def _get_date():
    return datetime.date.today()


def get_year() -> str:
    return _get_date().year


def get_day() -> int:
    return _get_date().day


def get_dirnames(path: str = DIR):
    return [dirs for dirs in os.listdir(os.path.join(path))]


def get_modules(year, days):
    _go_up()
    return [
        importlib.import_module(f"{year}.day_{day:02}")
        for day in range(1, int(days)+1)
    ]


def get_input(year, day):
    req = urllib.request.Request(
        URL.format(year, day),
    )
    return urllib.request.urlopen(req).read().decode()


def number_of_files(dir_path):
    return sum(
        True for path in os.listdir(dir_path)
        if os.path.isfile(os.path.join(dir_path, path))
    )


def get_data(filename: str):
    with open(filename) as f:
        return f.read().splitlines()
