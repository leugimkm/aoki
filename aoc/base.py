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
    parser.add_argument(
        "day",
        nargs="?",
        type=int,
        default=get_day(),
        choices=DAYS,
        help="1-25 (default: %(default)s)",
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
    return parser.parse_args()
