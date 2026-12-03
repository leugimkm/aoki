import webbrowser

from base import parse_args
from client import AocClient
from creator import FileCreator
from prototools.utils import text_align
from solver import PuzzleSolver
from utils import create_file, parse
from utils import get_console_width as width

URL = "https://adventofcode.com/{}/day/{}"


def _new(year: int, day: int, open_browser: bool = True) -> None:
    client = AocClient()
    data = client.get_input(year, day) or ""
    html = client.get_html(year, day) or ""
    title, content = parse(html)
    creator = FileCreator(str(year), str(day), data, title, content)
    creator.create_files()
    if open_browser:
        webbrowser.open_new_tab(URL.format(year, day))


def _update(year: int, day: int) -> None:
    client = AocClient()
    html = client.get_html(year, day)
    if not html:
        html = ""
    title, content = parse(html)
    creator = FileCreator(str(year), str(day), "", title=title, content=content)
    creator.update_puzzle_readme()


def main():
    args = parse_args()
    solver = PuzzleSolver(args.year, args.day)
    if args.test:
        text_align("Test", width=width())
        solver.run_test()
    elif args.all:
        text_align(f"All from {args.year}", width=width())
        solver.run_all()
    elif args.download:
        aoc = AocClient()
        content = aoc.get_input(args.year, args.day)
        if content is None:
            raise ValueError("Failed to download puzzle input.")
        create_file(
            f"puzzles/{args.year}/inputs/{args.day:02d}.in",
            content=content,
        )
    elif args.new:
        text_align(f"Creating puzzle {args.year} day {args.day:02d}", width=width())
        _new(args.year, args.day)
    elif args.update:
        text_align(f"Updating README for {args.year} day {args.day:02d}", width=width())
        _update(args.year, args.day)
    elif args.suite:
        from test import run_suite

        text_align("Running test suite", width=width())
        run_suite()
    else:
        text_align("Puzzle input", width=width())
        solver.run()


if __name__ == "__main__":
    main()
