from base import parse_args
from solver import Solver


def main():
    args = parse_args()
    solver = Solver()

    if args.run:
        solver.run()
    if args.test:
        solver.run_test()
    if args.all:
        solver.run_all()


if __name__ == "__main__":
    main()
