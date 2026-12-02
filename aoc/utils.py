import importlib
import shutil
import sys
from datetime import date
from pathlib import Path
from types import ModuleType


def get_console_width() -> int:
    return shutil.get_terminal_size().columns


def get_year() -> int:
    return date.today().year


def get_day() -> int:
    return date.today().day


def get_date() -> tuple[int, int]:
    today = date.today()
    return today.year, today.day


def get_dirnames(path: str | Path) -> list[str]:
    return [entry.name for entry in Path(path).iterdir() if entry.is_dir()]


def get_modules(
    year: str | int, days: int, dirname: str, module_path: str
) -> list[ModuleType]:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / dirname))
    return [
        importlib.import_module(module_path.format(year=year, day=day))
        for day in range(1, days + 1)
    ]


def get_data(filename: str | Path) -> list[str]:
    return Path(filename).read_text(encoding="utf-8").splitlines()


def get_test(year: int | str, test_dir: str | Path) -> list[tuple[str, ...]]:
    return [tuple(s.split(" | ")) for s in get_data(Path(test_dir) / f"{year}.in")]


def create_file(filename: str | Path, content: str = "", mode="w") -> None:
    path = Path(filename)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open(mode, encoding="utf-8") as f:
        f.write(content)
