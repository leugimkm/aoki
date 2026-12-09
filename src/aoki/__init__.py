from importlib.metadata import PackageNotFoundError, version

from .client import AocClient
from .config import AocConfig, load_config
from .creator import FileCreator
from .models import Data, Puzzle, PuzzleSolver
from .utils import (
    create_file,
    get_data,
    get_date,
    get_day,
    get_dirnames,
    get_modules,
    get_test,
    get_year,
    parse,
)
from .workspace import Workspace

try:
    __version__ = version("aoki")
except PackageNotFoundError:
    __version__ = "0.0.0"

__all__ = [
    "AocClient",
    "AocConfig",
    "Data",
    "FileCreator",
    "Puzzle",
    "PuzzleSolver",
    "Workspace",
    "create_file",
    "get_data",
    "get_date",
    "get_day",
    "get_dirnames",
    "get_modules",
    "get_test",
    "get_year",
    "load_config",
    "parse",
]
