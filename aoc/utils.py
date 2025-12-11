import importlib
import os
import shutil
import sys
from datetime import date
from types import ModuleType
from typing import Any, List, Tuple, Union


def get_console_width():
    return shutil.get_terminal_size().columns


def get_year() -> int:
    return date.today().year


def get_day() -> int:
    return date.today().day


def get_date() -> Tuple[int, int]:
    return get_year(), get_day()


def get_dirnames(path: str) -> List[Any]:
    return [dirs for dirs in os.listdir(os.path.join(path))]


def get_modules(
    year: str,
    days: int,
    dirname: str,
    module_path: str,
) -> List[ModuleType]:
    sys.path.append(os.path.join(os.path.dirname(__file__), "..", dirname))
    return [
        importlib.import_module(module_path.format(year, day))
        for day in range(1, int(days) + 1)
    ]


def get_data(filename: str) -> List[str]:
    with open(filename) as f:
        return f.read().splitlines()


def get_test(year: Union[int, str], test_dir: str) -> list[tuple[str, ...]]:
    return [tuple(s.split(" | ")) for s in get_data(f"{test_dir}/{year}.in")]


def create_file(filename: str, content: str, mode="w") -> None:
    with open(filename, mode, encoding="utf-8") as f:
        f.write(content)
