from base import parse_args
from solver import PuzzleSolver

def main():
    args = parse_args()
    solver = PuzzleSolver(args.year, args.day)

    if args.test:
        solver.run_test()
    if args.all:
        solver.run_all()
    if not args.test and (args.day or args.run):
        solver.run()


if __name__ == "__main__":
    main()
