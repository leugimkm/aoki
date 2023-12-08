from textwrap import dedent

DIR: str = "puzzles"
TEST_DIR: str = "tests"
TEST_FILE: str = "test.cover"
INPUT_FILE: str = "puzzles/{}/inputs/{:02}.in"
PUZZLE_FILE: str = "puzzles/{}/day_{:02}.py"
MODULE_PATH: str = "{}.day_{:02}"
BODY: str = dedent("""\


def _parse(data):
    return


def part_one(data):
    data = _parse(data)
    return


def part_two(data):
    data = _parse(data)
    return

"""
)
