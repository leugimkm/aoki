from base import parse_args
from solver import PuzzleSolver
from client import AocClient
from utils import create_file

from prototools.utils import text_align


def main():
    args = parse_args()
    solver = PuzzleSolver(args.year, args.day)
    if args.test:
        text_align("Test")
        solver.run_test()
    elif args.all:
        text_align(f"All from {args.year}")
        solver.run_all()
    elif args.download:
        aoc = AocClient()
        create_file(
            f"puzzles/{args.year}/inputs/{args.day:02d}.in",
            content=aoc.get(args.year, args.day),
        )
    else:
        text_align("Puzzle input")
        solver.run()


if __name__ == "__main__":
    main()
