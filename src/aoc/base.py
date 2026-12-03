import textwrap
from argparse import ArgumentParser, Namespace, RawDescriptionHelpFormatter

from .config import CLASSIC_START_YEAR, MODERN_START_YEAR, max_days_for_year
from .utils import get_date


def _build_parser(
    years: range, default_year: int, max_day: int, default_day: int
) -> ArgumentParser:
    parser = ArgumentParser(
        prog="aoc",
        formatter_class=RawDescriptionHelpFormatter,
        description=textwrap.dedent(
            """\
            Advent of Code
            --------------
                A simple CLI tool to manage and run Advent of Code solutions.
            """
        ),
        epilog="",
    )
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
            f"(1-25 before {MODERN_START_YEAR},"
            f" 1-12 from {MODERN_START_YEAR}; default: %(default)s)"
        ),
    )
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument(
        "-n",
        "--new",
        action="store_true",
        help="Create puzzle files, download input, and open puzzle page",
    )
    actions.add_argument(
        "-r",
        "--run",
        action="store_true",
        help="Run the solution using downloaded input",
    )
    actions.add_argument(
        "-a",
        "--all",
        action="store_true",
        help="Run all available solutions",
    )
    actions.add_argument(
        "-t",
        "--test",
        action="store_true",
        help="Run the solution using sample data",
    )
    actions.add_argument(
        "-d",
        "--download",
        action="store_true",
        help="Download puzzle input",
    )
    actions.add_argument(
        "-u",
        "--update",
        action="store_true",
        help="Update or regenerate puzzle README file",
    )
    actions.add_argument(
        "-s",
        "--suite",
        action="store_true",
        help="Run the full unittest suite",
    )
    return parser


def parse_args() -> Namespace:
    yy, dd = get_date()
    years = range(CLASSIC_START_YEAR, max(CLASSIC_START_YEAR, yy) + 1)
    default_yy = yy if yy in years else years[-1]

    _parser = ArgumentParser(add_help=False)
    _parser.add_argument("year", nargs="?", type=int, default=default_yy)
    _parser.add_argument("day", nargs="?", type=int, default=dd)
    known, _ = _parser.parse_known_args()

    target_year = known.year if known.year in years else default_yy
    max_day = max_days_for_year(target_year)
    days = range(1, max_day + 1)
    default_dd = dd if dd in days else days[-1]

    parser = _build_parser(
        years=years,
        default_year=default_yy,
        max_day=max_day,
        default_day=default_dd,
    )
    return parser.parse_args()
