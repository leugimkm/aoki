from collections.abc import Callable

from prototools.utils import text_align

from .base import parse_args
from .client import AocClient
from .solver import PuzzleSolver
from .utils import get_console_width as width
from .workflow import create_new_puzzle, download_puzzle_input, update_puzzle_readme


def _lazy_factory[T](factory: Callable[[], T]) -> Callable[[], T]:
    instance: T | None = None

    def get() -> T:
        nonlocal instance
        if instance is None:
            instance = factory()
        return instance

    return get


def main():
    args = parse_args()
    get_client = _lazy_factory(AocClient)
    get_solver = _lazy_factory(lambda: PuzzleSolver(args.year, args.day))

    if args.test:
        text_align("Test", width=width())
        get_solver().run_test()
    elif args.all:
        text_align(f"All from {args.year}", width=width())
        get_solver().run_all()
    elif args.download:
        download_puzzle_input(get_client(), args.year, args.day)
    elif args.new:
        text_align(f"Creating puzzle {args.year} day {args.day:02d}", width=width())
        create_new_puzzle(get_client(), args.year, args.day)
    elif args.update:
        text_align(f"Updating README for {args.year} day {args.day:02d}", width=width())
        update_puzzle_readme(get_client(), args.year, args.day)
    elif args.suite:
        from .test import run_suite

        text_align("Running test suite", width=width())
        run_suite()
    else:
        text_align("Puzzle input", width=width())
        get_solver().run()


if __name__ == "__main__":
    main()
