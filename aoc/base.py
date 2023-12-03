import textwrap
from argparse import ArgumentParser, RawDescriptionHelpFormatter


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
        "--date",
        action="store_true",
        help="Set date: year and day"
    )
    return parser.parse_args()
