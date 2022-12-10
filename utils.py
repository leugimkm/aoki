import importlib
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
        for day in range(1, days+1)
    ]


def get_data(filename):
    with open(filename) as f:
        return f.read().splitlines()
