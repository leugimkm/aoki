import unittest
from collections.abc import Callable, Iterator
from types import ModuleType

from .config import AocConfig
from .utils import get_data, get_modules, get_test, get_year

PartSolver = Callable[[list[str]], object]


class SolutionTest(unittest.TestCase):
    """Test Advent of Code solutions against their expected answers.

    Loads the available solution modules and puzzle inputs for the
    current Advent of Code year, then verifies that both solution
    parts return the expected results.

    Tests are executed independently for each puzzle day and solution
    part using unittest subtests.

    Attributes:
        config (AocConfig): Advent of Code application configuration.
        year (int): Current Advent of Code event year.
        max_day (int): Maximum puzzle day supported for the current year.
        answers (list[tuple[str, ...]]): Expected answers for the
            available puzzle days.
        modules (dict[int, ModuleType]): Discovered puzzle solution
            modules indexed by their corresponding day.
        _inputs (dict[int, list[str]]): Puzzle input data indexed
            by puzzle day.
    """

    config: AocConfig
    year: int
    max_day: int
    answers: list[tuple[str, ...]]
    modules: dict[int, ModuleType]
    _inputs: dict[int, list[str]]

    @classmethod
    def setUpClass(cls) -> None:
        """Initialize shared test resources for the test class.

        Retrieves the current Advent of Code year, determines its
        maximum puzzle day, loads the expected answers, discovers
        available solution modules, and reads their corresponding
        puzzle input files.

        The loaded resources are shared across all test methods
        to avoid repeatedly accessing the filesystem.

        Raises:
            FileNotFoundError: If a required expected answers or
                puzzle input file does not exist.
            ValueError: If the current year or configuration values
                cannot be converted to the expected types.
        """
        super().setUpClass()
        cls.year = get_year()
        cls.max_day = cls.config.max_day_for(cls.year)
        cls.answers = get_test(cls.year, cls.config)
        cls.modules = get_modules(cls.year, cls.max_day, cls.config)
        cls._inputs = {
            day: get_data(cls.config.input_file(cls.year, day)) for day in cls.modules
        }

    def _iter_solutions(self) -> Iterator[tuple[int, ModuleType, list[str]]]:
        """Iterate over available puzzle solutions and their input data.

        Processes discovered solution modules in ascending order
        of puzzle day and retrieves the corresponding cached input.

        Yields:
            tuple[int, ModuleType, list[str]]: Tuple containing
            the puzzle day, its solution module, and its input lines.

        Raises:
            unittest.SkipTest: If no solution modules are available
                for the current Advent of Code year.
            KeyError: If input data for a discovered solution day
                is missing from the cached inputs.
        """
        if not self.modules:
            self.skipTest(f"No solution modules found for year {self.year}")
        for day, module in sorted(self.modules.items()):
            yield day, module, self._inputs[day]

    def _assert_part(self, part_index: int, part_name: str) -> None:
        """Verify the expected results of a specific solution part.

        Iterates over all available puzzle solutions, checks that
        the requested solution function exists, retrieves its
        expected answer, and compares the actual result against
        the expected value.

        Each puzzle day is executed as an independent unittest
        subtest so that failures can be identified individually.

        Args:
            part_index (int): Zero-based index of the expected answer
                within the corresponding answers tuple.
            part_name (str): Name of the solution function to execute,
                such as ``part_one`` or ``part_two``.

        """
        for day, module, data in self._iter_solutions():
            with self.subTest(day=day, part=part_name):
                if not hasattr(module, part_name):
                    self.fail(f"Missing {part_name} in day {day:02} module")
                self.assertLess(
                    day - 1,
                    len(self.answers),
                    f"Missing expected answers row for day {day}",
                )
                row = self.answers[day - 1]
                self.assertLess(
                    part_index,
                    len(row),
                    f"Missing {part_name} expected answer for day {day}",
                )
                solver: PartSolver = getattr(module, part_name)
                self.assertEqual(str(solver(data)), row[part_index])

    def test_part_one(self) -> None:
        """Verify the results of all available first solution parts.

        Executes each puzzle module's ``part_one`` function and
        compares its result against the corresponding expected answer.
        """
        self._assert_part(0, "part_one")

    def test_part_two(self) -> None:
        """Verify the results of all available second solution parts.

        Executes each puzzle module's ``part_two`` function and
        compares its result against the corresponding expected answer.
        """
        self._assert_part(1, "part_two")


def run_suite(config: AocConfig) -> None:
    """Execute the Advent of Code solution test suite.

    Creates a dynamically configured test case using the provided
    application configuration, discovers its test methods, and
    executes them with the unittest text test runner.

    Terminates the application with a non-zero exit status if
    any test fails or produces an error.

    Args:
        config (AocConfig): Advent of Code application configuration.

    Raises:
        SystemExit: If one or more tests fail or produce errors.
    """
    bound_case = type("BoundSolutionTest", (SolutionTest,), {"config": config})
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(bound_case)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful():
        raise SystemExit(1)
