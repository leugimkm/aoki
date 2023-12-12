from base import parse_args
from solver import PuzzleSolver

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
    else:
        text_align("Puzzle input")
        solver.run()


if __name__ == "__main__":
    main()
