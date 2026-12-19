from collections.abc import Callable, Generator
from dataclasses import dataclass, field
from types import ModuleType

from .config import AocConfig
from .utils import get_data, get_modules

Result = str | int


def _to_int(value: int | str) -> int:
    """Convert a value to an integer.

    Returns the original value when it is already an integer.
    Otherwise, converts the string representation to an integer.

    Args:
        value (int | str): Value to convert.

    Returns:
        int: Converted integer value.

    Raises:
        ValueError: If the string cannot be converted to an integer.
        TypeError: If the value is not a valid integer or string.
    """
    return value if isinstance(value, int) else int(value)


@dataclass
class Data:
    """Manage input and sample data for Advent of Code puzzles.

    Provides access to puzzle input files and sample input files
    using the configured workspace paths.

    Attributes:
        config (AocConfig): Advent of Code application configuration.
        year (int): Advent of Code event year.
        day (int): Puzzle day.
    """

    config: AocConfig
    year: int
    day: int

    def __post_init__(self) -> None:
        """Normalize the puzzle year and day values.

        Converts the year and day attributes to integers to ensure
        consistent usage throughout the class.
        """
        self.year = _to_int(self.year)
        self.day = _to_int(self.day)

    def day_data(self, day: int) -> list[str]:
        """Retrieve the input data for a specific puzzle day.

        Resolves the corresponding input file using the application
        configuration and reads its contents.

        Args:
            day (int): Puzzle day whose input data should be retrieved.

        Returns:
            list[str]: Puzzle input lines.
        """
        return get_data(self.config.input_file(self.year, day))

    def input(self) -> list[str]:
        """Retrieve the input data for the configured puzzle day.

        Returns:
            list[str]: Input lines for the current puzzle.
        """
        return self.day_data(self.day)

    def day_sample(self, day: int) -> list[str]:
        """Retrieve the sample data for a specific puzzle day.

        Resolves the corresponding sample file using the application
        configuration and reads its contents.

        Args:
            day (int): Puzzle day whose sample data should be retrieved.

        Returns:
            list[str]: Puzzle sample input lines.
        """
        return get_data(self.config.sample_file(self.year, day))

    def test(self) -> list[str]:
        """Retrieve the sample data for the configured puzzle day.

        Returns:
            list[str]: Sample input lines for the current puzzle.
        """
        return self.day_sample(self.day)


@dataclass
class Puzzle:
    """Load and execute Advent of Code puzzle solutions.

    Discovers the available solution modules for a specific year
    and provides methods to execute individual puzzles or all
    available solutions.

    Attributes:
        config (AocConfig): Advent of Code application configuration.
        year (int): Advent of Code event year.
        day (int): Puzzle day.
        solutions (dict[int, ModuleType]): Dictionary mapping puzzle
            days to their corresponding solution modules.
        solution (ModuleType): Solution module for the configured
            puzzle day.
    """

    config: AocConfig
    year: int
    day: int
    solutions: dict[int, ModuleType] = field(init=False)
    solution: ModuleType = field(init=False)

    def __post_init__(self) -> None:
        """Normalize puzzle identifiers and load solution modules.

        Converts the year and day values to integers, discovers the
        available solution modules, and retrieves the requested
        puzzle solution.

        Raises:
            FileNotFoundError: If no solution module exists for
                the configured puzzle day.
        """
        self.year = _to_int(self.year)
        self.day = _to_int(self.day)
        self.solutions = get_modules(
            self.year, self.config.max_day_for(self.year), self.config
        )
        if self.day not in self.solutions:
            raise FileNotFoundError(
                f"Solution not found: {self.config.solution_file(self.year, self.day)}"
            )
        self.solution = self.solutions[self.day]

    @staticmethod
    def _solve(solution: ModuleType, data: list[str]) -> tuple[Result, Result]:
        """Execute both parts of a puzzle solution.

        Validates that the solution module contains the required
        ``part_one`` and ``part_two`` functions before executing them.

        Args:
            solution (ModuleType): Python module containing the puzzle
                solution functions.
            data (list[str]): Input data passed to both solution parts.

        Returns:
            tuple[Result, Result]: Results returned by ``part_one``
            and ``part_two``, respectively.

        Raises:
            AttributeError: If the solution module does not define
                either ``part_one`` or ``part_two``.
        """
        for attr in ("part_one", "part_two"):
            if not hasattr(solution, attr):
                raise AttributeError(
                    f"Solution module '{solution.__name__}' is missing '{attr}'"
                )
        return solution.part_one(data), solution.part_two(data)

    def run(self, data: list[str]) -> tuple[Result, Result]:
        """Execute both parts of the configured puzzle solution.

        Args:
            data (list[str]): Input data passed to the solution functions.

        Returns:
            tuple[Result, Result]: Results returned by both puzzle parts.
        """
        return self._solve(self.solution, data)

    def run_all(
        self, get_day_data: Callable[[int], list[str]]
    ) -> Generator[tuple[tuple[Result, Result], int]]:
        """Execute all discovered puzzle solutions for the configured year.

        Processes solution modules in ascending order of puzzle day.
        Retrieves the corresponding input data using the provided
        data retrieval function.

        Args:
            get_day_data (Callable[[int], list[str]]): Function that
                receives a puzzle day and returns its input lines.

        Yields:
            tuple[tuple[Result, Result], int]: A tuple containing
            the results of both puzzle parts and the corresponding
            puzzle day.
        """
        for day, solution in sorted(self.solutions.items()):
            yield self._solve(solution, get_day_data(day)), day


class PuzzleSolver:
    """Coordinate puzzle data retrieval and solution execution.

    Combines the ``Puzzle`` and ``Data`` classes to execute individual
    puzzle solutions, run sample tests, or process all available
    solutions for a specific Advent of Code year.

    Attributes:
        config (AocConfig): Advent of Code application configuration.
        year (int): Advent of Code event year.
        day (int): Puzzle day.
        puzzle (Puzzle): Puzzle instance responsible for loading
            and executing solution modules.
        data (Data): Data instance responsible for retrieving
            puzzle inputs and sample data.
    """

    def __init__(self, config: AocConfig, year: int, day: int) -> None:
        """Initialize the puzzle solver.

        Creates the puzzle and data managers using the provided
        application configuration and puzzle identifiers.

        Args:
            config (AocConfig): Advent of Code application configuration.
            year (int): Advent of Code event year.
            day (int): Puzzle day.
        """
        self.config = config
        self.year = year
        self.day = day
        self.puzzle = Puzzle(config, year, day)
        self.data = Data(config, year, day)

    def _run_with(
        self, dataset: Callable[[], list[str]], day: int | None = None
    ) -> None:
        """Execute a puzzle using a specified data source.

        Retrieves the input data through the provided callable,
        executes both solution parts, and displays their results.

        Args:
            dataset (Callable[[], list[str]]): Callable that returns
                the input lines to process.
            day (int | None): Optional puzzle day used in the output.
                Defaults to the configured puzzle day.
        """
        target_day = self.day if day is None else day
        part_one, part_two = self.puzzle.run(dataset())
        self._show(part_one, part_two, target_day)

    def run(self) -> None:
        """Execute the configured puzzle using its actual input data.

        Retrieves the puzzle input, executes both solution parts,
        and displays their results.
        """
        self._run_with(self.data.input)

    def run_test(self) -> None:
        """Execute the configured puzzle using its sample input data.

        Retrieves the sample input, executes both solution parts,
        and displays their results.
        """
        self._run_with(self.data.test)

    def run_all(self) -> None:
        """Execute all available puzzle solutions for the configured year.

        Retrieves the input data for each puzzle day, executes both
        solution parts, and displays the results in ascending order
        of puzzle day.
        """
        for (part_one, part_two), day in self.puzzle.run_all(self.data.day_data):
            self._show(part_one, part_two, day)

    def _show(self, one: Result, two: Result, day: int) -> None:
        """Display the results of both puzzle parts.

        Prints the Advent of Code year, puzzle day, and results
        returned by both solution functions.

        Args:
            one (Result): Result of the first puzzle part.
            two (Result): Result of the second puzzle part.
            day (int): Puzzle day associated with the results.
        """
        print(f"--- AOC {self.year} ... Day {day:02} ---")
        print(f"Part one: {one}")
        print(f"Part two: {two}")
