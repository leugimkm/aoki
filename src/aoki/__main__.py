import logging
import sys

from .base import build_help, parse_args, parse_init
from .client import AocClient
from .models import PuzzleSolver
from .utils import lazy_factory, show
from .workflow import download_input, new_puzzle, update_readme
from .workspace import Workspace

logger = logging.getLogger(__name__)


def _configure_logging() -> None:
    """Configure the application logging system.

    Initializes the root logging configuration with the INFO level
    and a message-only output format, without additional metadata
    such as timestamps or logger names.
    """
    logging.basicConfig(level=logging.INFO, format="%(message)s")


def main() -> None:
    """Execute the AoKI command-line application.

    Configures logging, processes help and workspace initialization
    commands, loads the existing workspace configuration, and
    dispatches the requested Advent of Code operation.

    Supported operations include running puzzle solutions, executing
    sample tests, running all available solutions, downloading puzzle
    inputs, creating new puzzle files, updating puzzle READMEs,
    and verifying solutions against expected answers.

    Client and solver instances are initialized lazily so that
    unnecessary resources are not created when their functionality
    is not required.

    Raises:
        SystemExit: If workspace discovery fails or argument parsing
            terminates the application due to invalid arguments
            or an explicit exit request.
    """
    _configure_logging()

    if any(flag in sys.argv[1:] for flag in ("-h", "--help")):
        build_help().parse_args()
        return

    if len(sys.argv) > 1 and sys.argv[1] == "init":
        parse_init()
        config = Workspace().init()
        show(f"Workspace initialized: {config.workspace}")
        return

    try:
        workspace = Workspace.discover()
        config = workspace.load()
    except FileNotFoundError as e:
        logger.error("Error: %s", e)
        sys.exit(1)

    args = parse_args(config)
    get_client = lazy_factory(lambda: AocClient(config))
    get_solver = lazy_factory(lambda: PuzzleSolver(config, args.year, args.day))

    if args.test:
        show("Test")
        get_solver().run_test()
    elif args.all:
        show(f"All from {args.year}")
        get_solver().run_all()
    elif args.download:
        download_input(config, get_client(), args.year, args.day)
    elif args.new:
        show(f"Creating puzzle {args.year} day {args.day:02d}")
        new_puzzle(config, get_client(), args.year, args.day)
    elif args.update:
        show(f"Updating README for {args.year} day {args.day:02d}")
        update_readme(config, get_client(), args.year, args.day)
    elif args.suite:
        from .test import run_suite

        show("Running test suite")
        run_suite(config)
    else:
        show("Puzzle input")
        get_solver().run()


if __name__ == "__main__":
    main()
