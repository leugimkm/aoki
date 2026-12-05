from .base import parse_args
from .client import AocClient
from .solver import PuzzleSolver
from .utils import lazy_factory, show
from .workflow import download_input, new_puzzle, update_readme


def main():
    args = parse_args()
    get_client = lazy_factory(AocClient)
    get_solver = lazy_factory(lambda: PuzzleSolver(args.year, args.day))

    if args.test:
        show("Test")
        get_solver().run_test()
    elif args.all:
        show(f"All from {args.year}")
        get_solver().run_all()
    elif args.download:
        download_input(get_client(), args.year, args.day)
    elif args.new:
        show(f"Creating puzzle {args.year} day {args.day:02d}")
        new_puzzle(get_client(), args.year, args.day)
    elif args.update:
        show(f"Updating README for {args.year} day {args.day:02d}")
        update_readme(get_client(), args.year, args.day)
    elif args.suite:
        from .test import run_suite

        show("Running test suite")
        run_suite()
    else:
        show("Puzzle input")
        get_solver().run()


if __name__ == "__main__":
    main()
