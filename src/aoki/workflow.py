import webbrowser

from .client import AocClient
from .config import AocConfig
from .creator import FileCreator
from .utils import create_file, parse


def _build_creator(
    config: AocConfig, client: AocClient, year: int, day: int, data: str = ""
) -> FileCreator:
    """Build a file creator using the puzzle description and input data.

    Retrieves the puzzle HTML page, extracts its title and description,
    and initializes a FileCreator instance with the provided input data.

    Args:
        config (AocConfig): Advent of Code application configuration.
        client (AocClient): HTTP client used to retrieve puzzle information.
        year (int): Advent of Code event year.
        day (int): Puzzle day.
        data (str): Puzzle input content. Defaults to an empty string.

    Returns:
        FileCreator: Initialized file creator containing the puzzle
        metadata and input data.
    """
    html = client.get_html(year, day) or ""
    title, content = parse(html)
    return FileCreator(config, year, day, data, title=title, content=content)


def new_puzzle(
    config: AocConfig, client: AocClient, year: int, day: int, open_browser: bool = True
) -> None:
    """Create all files associated with a new Advent of Code puzzle.

    Downloads the puzzle input, retrieves and parses the puzzle
    description, and creates the corresponding solution, input,
    README, sample, and test files.

    Optionally opens the puzzle page in the default web browser
    after creating the files.

    Args:
        config (AocConfig): Advent of Code application configuration.
        client (AocClient): HTTP client used to retrieve puzzle data.
        year (int): Advent of Code event year.
        day (int): Puzzle day.
        open_browser (bool): Whether to open the puzzle page in the
            default web browser. Defaults to ``True``.
    """
    data = client.get_input(year, day) or ""
    creator = _build_creator(config, client, year, day, data=data)
    creator.create_files()
    if open_browser:
        webbrowser.open_new_tab(config.get_url(year, day))


def update_readme(config: AocConfig, client: AocClient, year: int, day: int) -> None:
    """Update the README file associated with an Advent of Code puzzle.

    Retrieves the puzzle description, extracts its title and content,
    and updates the corresponding puzzle README file.

    Args:
        config (AocConfig): Advent of Code application configuration.
        client (AocClient): HTTP client used to retrieve puzzle information.
        year (int): Advent of Code event year.
        day (int): Puzzle day.
    """
    creator = _build_creator(config, client, year, day)
    creator.puzzle_readme()


def download_input(config: AocConfig, client: AocClient, year: int, day: int) -> None:
    """Download and save the input data for an Advent of Code puzzle.

    Retrieves the puzzle input from Advent of Code and writes it
    to the corresponding input file in the configured workspace.

    Args:
        config (AocConfig): Advent of Code application configuration.
        client (AocClient): HTTP client used to download puzzle input.
        year (int): Advent of Code event year.
        day (int): Puzzle day.

    Raises:
        ValueError: If the puzzle input cannot be downloaded.
    """
    data = client.get_input(year, day)
    if data is None:
        raise ValueError("Failed to download puzzle input.")
    create_file(config.input_file(year, day), content=data)
