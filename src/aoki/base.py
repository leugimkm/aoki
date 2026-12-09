import textwrap
from argparse import ArgumentParser, Namespace, RawDescriptionHelpFormatter

from .config import AocConfig
from .utils import get_date

_ACTIONS: tuple[tuple[str, str, str, str], ...] = (
    ("-n", "--new", "new", "Create puzzle files, download input, and open puzzle page"),
    ("-r", "--run", "run", "Run the solution using downloaded input"),
    ("-a", "--all", "all", "Run all available solutions for the selected year"),
    ("-t", "--test", "test", "Run the solution using sample data"),
    ("-d", "--download", "download", "Download puzzle input"),
    ("-u", "--update", "update", "Update or regenerate puzzle README file"),
    ("-s", "--suite", "suite", "Verify solutions against expected answers"),
)
_DESCRIPTION = textwrap.dedent(
    """\
    [A]dvent [o]f [K]ode [I]nterface
    --------------------------------
        A CLI toolkit for automating Advent of Code workflows.
    """
)


def _make_parser(*, add_help: bool = True) -> ArgumentParser:
    parser = ArgumentParser(
        prog="aoki",
        formatter_class=RawDescriptionHelpFormatter,
        description=_DESCRIPTION,
        add_help=add_help,
    )
    return parser


def _add_actions(parser: ArgumentParser) -> None:
    group = parser.add_mutually_exclusive_group()
    for short, long, dest, help_text in _ACTIONS:
        group.add_argument(short, long, dest=dest, action="store_true", help=help_text)


def build_help() -> ArgumentParser:
    parser = _make_parser(add_help=True)
    parser.add_argument("year", nargs="?", type=int, help="Puzzle year")
    parser.add_argument("day", nargs="?", type=int, help="Puzzle day")
    _add_actions(parser)
    return parser


def _build_parser(
    config: AocConfig, years: range, default_year: int, max_day: int, default_day: int
) -> ArgumentParser:
    parser = _make_parser(add_help=True)
    parser.add_argument(
        "year",
        nargs="?",
        type=int,
        default=default_year,
        choices=years,
        help=f"{years.start}-{years.stop - 1} (default: %(default)s)",
    )
    parser.add_argument(
        "day",
        nargs="?",
        type=int,
        default=default_day,
        choices=range(1, max_day + 1),
        help=(
            f"1-{max_day} for {default_year} "
            f"(1-{config.old_max_day} before {config.start_year}, "
            f"1-{config.max_day} from {config.start_year}; default: %(default)s)"
        ),
    )
    group = parser.add_mutually_exclusive_group()
    for short, long, dest, help_text in _ACTIONS:
        group.add_argument(short, long, dest=dest, action="store_true", help=help_text)
    return parser


def parse_init() -> Namespace:
    parser = ArgumentParser(prog="aoki")
    parser.add_argument("command", choices=["init"])
    return parser.parse_args()


def parse_args(config: AocConfig) -> Namespace:
    current_year, current_day = get_date()
    years = range(config.old_start_year, max(config.old_start_year, current_year) + 1)
    default_year = current_year if current_year in years else years[-1]

    pre_parser = ArgumentParser(add_help=False)
    pre_parser.add_argument("year", nargs="?", type=int, default=default_year)
    known, _ = pre_parser.parse_known_args()

    target_year = known.year if known.year in years else default_year
    max_day = config.max_day_for(target_year)
    default_day = current_day if 1 <= current_day <= max_day else max_day
    parser = _build_parser(
        config,
        years=years,
        default_year=default_year,
        max_day=max_day,
        default_day=default_day,
    )
    return parser.parse_args()
