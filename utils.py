import datetime
import importlib
import os
import urllib

URL = "https://adventofcode.com/{}/day/{}/input"


def get_input(year, day):
    req = urllib.request.Request(
        URL.format(year, day),
    )
    return urllib.request.urlopen(req).read().decode()


def get_modules(year, days):
    return [
        importlib.import_module(f"{year}.day_{day:02}")
        for day in range(1, int(days)+1)
    ]


def number_of_files(dir_path):
    return sum(
        True for path in os.listdir(dir_path)
        if os.path.isfile(os.path.join(dir_path, path))
    )


def _get_date():
    return datetime.date.today()


def get_year():
    return _get_date().year


def get_day():
    return _get_date().day


def get_data(filename):
    with open(filename) as f:
        return f.read().splitlines()
