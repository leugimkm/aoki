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
    """Create the base command-line argument parser.

    Configures the application name, description, and help formatter
    used by the AoKI command-line interface.

    Args:
        add_help (bool): Whether to include the default help argument.
            Defaults to ``True``.

    Returns:
        ArgumentParser: Configured base argument parser.
    """
    parser = ArgumentParser(
        prog="aoki",
        formatter_class=RawDescriptionHelpFormatter,
        description=_DESCRIPTION,
        add_help=add_help,
    )
    return parser


def _add_actions(parser: ArgumentParser) -> None:
    """Add mutually exclusive puzzle actions to an argument parser.

    Registers all supported short and long action options using
    the definitions stored in ``_ACTIONS``.

    Only one action can be selected at a time. Each action is
    represented by a boolean flag.

    Args:
        parser (ArgumentParser): Argument parser to configure.
    """
    group = parser.add_mutually_exclusive_group()
    for short, long, dest, help_text in _ACTIONS:
        group.add_argument(short, long, dest=dest, action="store_true", help=help_text)


def build_help() -> ArgumentParser:
    """Build the general AoKI help argument parser.

    Creates a parser containing optional positional arguments
    for the Advent of Code year and puzzle day, together with
    all supported mutually exclusive actions.

    Unlike the main parser, this parser does not restrict the
    year or day to the configured supported ranges.

    Returns:
        ArgumentParser: Parser configured with the general
        command-line arguments and action options.
    """
    parser = _make_parser(add_help=True)
    parser.add_argument("year", nargs="?", type=int, help="Puzzle year")
    parser.add_argument("day", nargs="?", type=int, help="Puzzle day")
    _add_actions(parser)
    return parser


def _build_parser(
    config: AocConfig, years: range, default_year: int, max_day: int, default_day: int
) -> ArgumentParser:
    """Build the main argument parser using the application configuration.

    Configures the optional year and day positional arguments with
    their supported ranges and default values. Also registers all
    available mutually exclusive puzzle actions.

    The allowed puzzle day range depends on the selected year and
    the legacy or current Advent of Code configuration.

    Args:
        config (AocConfig): Advent of Code application configuration.
        years (range): Supported Advent of Code years.
        default_year (int): Default year used when no year is provided.
        max_day (int): Maximum puzzle day allowed for the selected year.
        default_day (int): Default puzzle day used when no day is provided.

    Returns:
        ArgumentParser: Fully configured command-line argument parser.
    """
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
    """Parse the arguments for the workspace initialization command.

    Creates a minimal argument parser that accepts only the ``init``
    command as its positional argument.

    Returns:
        Namespace: Parsed command-line arguments containing the
        initialization command.

    Raises:
        SystemExit: If the provided arguments do not match the
            expected command or if parsing fails.
    """
    parser = ArgumentParser(prog="aoki")
    parser.add_argument("command", choices=["init"])
    return parser.parse_args()


def parse_args(config: AocConfig) -> Namespace:
    """Parse the main AoKI command-line arguments.

    Determines the default Advent of Code year and puzzle day using
    the current local date and the supported configuration ranges.

    First, identifies the target year from the provided positional
    argument. Then determines the maximum allowed puzzle day for
    that year and builds the corresponding argument parser.

    If the provided year is outside the supported range, the default
    year is used to determine the puzzle day constraints.

    Args:
        config (AocConfig): Advent of Code application configuration.

    Returns:
        Namespace: Parsed command-line arguments containing the
        selected year, puzzle day, and action flags.

    Raises:
        SystemExit: If the provided arguments are invalid or if
            argument parsing fails.
    """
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
