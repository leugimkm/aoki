from base import parse_args
from solver import Solver

from prototools.inputs import menu_input, int_input

from utils import get_dirnames


def main():
    args = parse_args()
    solver = Solver()

    if args.run:
        solver.run()
    if args.test:
        solver.run_test()
    if args.all:
        solver.run_all()
    if args.date:
        year = menu_input(get_dirnames(), numbers=True)
        day = int_input("Day: ", min=1, max=25)
        solver.year = year
        solver.day = day
        solver.run()


if __name__ == "__main__":
    main()
