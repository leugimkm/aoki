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

                A simple tool to solve Advent of Code problems.
        """
        ),
        epilog="",
    )
    parser.add_argument(
        "-r",
        "--run",
        action="store_true",
        help="Run program"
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
        help="Run tests"
    )
    parser.add_argument(
        "-y",
        "--year",
        action="store_true",
        help="Set year"
    )
    return parser.parse_args()
