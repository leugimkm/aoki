import textwrap
from argparse import ArgumentParser, RawDescriptionHelpFormatter

from utils import get_day, get_year

DAYS = range(1, 26)
YEARS = range(2015, get_year() + 1)


def parse_args():
    """Parse command-line arguments."""
    parser = ArgumentParser(
        prog="aoc",
        formatter_class=RawDescriptionHelpFormatter,
        description=textwrap.dedent("""\
            Advent of Code
            --------------
                A simple CLI tool to manage and run Advent of Code solutions.
        """),
        epilog="",
    )
    parser.add_argument(
        "year",
        nargs="?",
        type=int,
        default=get_year(),
        choices=YEARS,
        help=f"2015-{YEARS[-1]} (default: %(default)s)",
    )
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument(
        "day",
        nargs="?",
        type=int,
        default=get_day(),
        choices=DAYS,
        help="1-25 (default: %(default)s)",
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
    return parser.parse_args()
