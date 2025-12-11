from base import parse_args
from client import AocClient
from prototools.utils import text_align
from solver import PuzzleSolver
from utils import create_file, get_console_width


def main():
    args = parse_args()
    solver = PuzzleSolver(args.year, args.day)
    if args.test:
        text_align("Test", width=get_console_width())
        solver.run_test()
    elif args.all:
        text_align(f"All from {args.year}")
        solver.run_all()
    elif args.download:
        aoc = AocClient()
        content = aoc.get(args.year, args.day)
        if content is None:
            raise ValueError("Failed to download puzzle input.")
        create_file(
            f"puzzles/{args.year}/inputs/{args.day:02d}.in",
            content=content,
        )
    else:
        text_align("Puzzle input", width=get_console_width())
        solver.run()


if __name__ == "__main__":
    main()
