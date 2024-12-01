import textwrap
from argparse import ArgumentParser, RawDescriptionHelpFormatter

from utils import get_day, get_year

DAYS = range(1, 26)
YEARS = range(2015, get_year() + 1)


def parse_args():
    """Function to parse arguments."""
    parser = ArgumentParser(
        prog="aoc",
        formatter_class=RawDescriptionHelpFormatter,
        description=textwrap.dedent("""\
            Advent of Code
            --------------
                A simple tool to run solutions of Advent of Code problems.
        """
        ),
        epilog="",
    )
    parser.add_argument(
        "day",
        nargs="?",
        type=int,
        default=get_day(),
        choices=DAYS,
        help="1-25 (default: %(default)s)",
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
        "-r",
        "--run",
        action="store_true",
        help="Run current solution for this day"
    )
    parser.add_argument(
        "-a",
        "--all",
        action="store_true",
        help="Run all solutions"
    )
    parser.add_argument(
        "-t",
        "--test",
        action="store_true",
        help="Run sample test"
    )
    parser.add_argument(
        "-d",
        "--download",
        action="store_true",
        help="Download input",
    )
    return parser.parse_args()
