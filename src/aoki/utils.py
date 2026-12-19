import logging
import re
import sys
from collections.abc import Callable
from datetime import date
from importlib import import_module
from pathlib import Path
from shutil import get_terminal_size
from types import ModuleType

from bs4 import BeautifulSoup
from markdownify import markdownify as md

from .config import AocConfig

logger = logging.getLogger(__name__)


def lazy_factory[T](factory: Callable[[], T]) -> Callable[[], T]:
    """Create a lazily initialized factory with cached results.

    Wraps a factory function so that its result is created only when
    the returned callable is first invoked. Subsequent calls return
    the cached instance without invoking the original factory again.

    Args:
        factory (Callable[[], T]): Callable responsible for creating
            the instance.

    Returns:
        Callable[[], T]: Callable that lazily creates and returns
        the cached instance.

    """
    instance: T | None = None

    def get() -> T:
        nonlocal instance
        if instance is None:
            instance = factory()
        return instance

    return get


def get_console_width() -> int:
    """Get the current terminal width.

    Retrieves the number of columns available in the terminal.

    Returns:
        int: Number of terminal columns.

    """
    return get_terminal_size().columns


def _show(text: str, align: str = "right") -> str:
    """Format a message with terminal-width separator characters.

    Adds equals signs around the provided text according to the
    requested alignment. If the available terminal width is
    insufficient, returns the original text without formatting.

    Args:
        text (str): Message to format.
        align (str): Text alignment. Accepted values are ``left``,
            ``center``, and ``right``. Defaults to ``right``.

    Returns:
        str: Formatted message containing the text and separator
        characters.

    Raises:
        ValueError: If the specified alignment is not supported.

    """
    if align not in ("left", "center", "right"):
        raise ValueError(
            f"invalid alignment: {align!r}; expected 'left', 'center', or 'right'"
        )
    available = get_console_width() - len(text) - 2
    if available < 0:
        return text
    if align == "left":
        return f"{text} {'=' * (available + 1)}"
    if align == "right":
        return f"{'=' * (available + 1)} {text}"
    left = available // 2
    right = available - left
    return f"{'=' * left} {text} {'=' * right}"


def show(text: str, align: str = "right") -> None:
    """Log a formatted message using the application logger.

    Formats the provided message according to the terminal width
    and requested alignment, then sends it to the INFO logging level.

    Args:
        text (str): Message to display.
        align (str): Text alignment. Accepted values are ``left``,
            ``center``, and ``right``. Defaults to ``right``.

    Raises:
        ValueError: If the specified alignment is not supported.

    """
    logger.info(_show(text, align))


def get_date() -> tuple[int, int]:
    """Get the current year and day of the month.

    Retrieves the current local date and extracts its year and
    calendar day.

    Returns:
        tuple[int, int]: Tuple containing the current year and
        day of the month, respectively.

    """
    today = date.today()
    return today.year, today.day


def get_year() -> int:
    """Get the current calendar year.

    Returns:
        int: Current local calendar year.

    """
    return get_date()[0]


def get_day() -> int:
    """Get the current day of the month.

    Returns:
        int: Current local calendar day, ranging from 1 to 31.

    """
    return get_date()[1]


def get_dirnames(path: str | Path) -> list[str]:
    """Get the names of immediate subdirectories in a directory.

    Iterates over the specified directory and returns the names
    of its entries that are directories.

    Args:
        path (str | Path): Directory path to inspect.

    Returns:
        list[str]: Names of the immediate subdirectories.

    Raises:
        FileNotFoundError: If the specified directory does not exist.
        NotADirectoryError: If the specified path is not a directory.
        PermissionError: If access to the directory is denied.

    """
    return [entry.name for entry in Path(path).iterdir() if entry.is_dir()]


def get_data(filename: str | Path) -> list[str]:
    """Read a text file and return its contents as individual lines.

    Reads the specified file using UTF-8 encoding and splits
    its contents into lines without retaining line terminators.

    Args:
        filename (str | Path): Path to the text file.

    Returns:
        list[str]: File contents represented as a list of lines.

    Raises:
        FileNotFoundError: If the specified file does not exist.
        IsADirectoryError: If the specified path points to a directory.
        PermissionError: If access to the file is denied.
        UnicodeDecodeError: If the file contains invalid UTF-8 data.

    """
    return Path(filename).read_text(encoding="utf-8").splitlines()


def get_test(year: int | str, config: AocConfig) -> list[tuple[str, ...]]:
    """Load the expected answers for a specific Advent of Code year.

    Retrieves the corresponding expected answers file, reads its
    contents, and splits each line into fields using `` | `` as
    the field separator.

    Args:
        year (int | str): Advent of Code event year.
        config (AocConfig): Advent of Code application configuration.

    Returns:
        list[tuple[str, ...]]: Expected answers grouped into tuples,
        with each tuple representing one puzzle's answers.

    Raises:
        ValueError: If the year cannot be converted to an integer.
        FileNotFoundError: If the expected answers file does not exist.
        PermissionError: If access to the file is denied.

    """
    return [tuple(s.split(" | ")) for s in get_data(config.expected_answers(int(year)))]


def get_modules(year: str | int, days: int, config: AocConfig) -> dict[int, ModuleType]:
    """Discover and import available puzzle solution modules.

    Adds the configured solutions directory to ``sys.path`` when
    necessary, then searches for solution files corresponding to
    the specified year and day range.

    Existing solution files are dynamically imported and stored
    in a dictionary indexed by their puzzle day.

    Args:
        year (str | int): Advent of Code event year.
        days (int): Maximum puzzle day to inspect.
        config (AocConfig): Advent of Code application configuration.

    Returns:
        dict[int, ModuleType]: Dictionary mapping available puzzle
        days to their imported Python solution modules.

    Raises:
        ValueError: If the year cannot be converted to an integer.
        ModuleNotFoundError: If a discovered solution module or
            one of its dependencies cannot be imported.
        ImportError: If a solution module cannot be imported.

    """
    root = str(config.solutions_dir)
    if root not in sys.path:
        sys.path.insert(0, root)
    modules: dict[int, ModuleType] = {}
    for day in range(1, days + 1):
        module_file = config.solution_file(int(year), day)
        if module_file.is_file():
            module_name = f"{year}.day_{day:02}"
            modules[day] = import_module(module_name)
    return modules


def create_file(filename: str | Path, content: str = "", mode="w") -> None:
    """Create or write a text file, including its parent directories.

    Creates all missing parent directories before opening the
    destination file. Writes the specified content using UTF-8
    encoding and the requested file mode.

    Args:
        filename (str | Path): Destination file path.
        content (str): Text content to write. Defaults to an empty string.
        mode (str): File opening mode. Defaults to ``w``, which creates
            or overwrites the destination file.

    Raises:
        OSError: If the parent directories cannot be created or
            the file cannot be opened or written.
        ValueError: If the specified file mode is invalid.

    """
    path = Path(filename)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open(mode, encoding="utf-8") as f:
        f.write(content)


def _extract_day_and_title(soup: BeautifulSoup) -> tuple[str, str]:
    """Extract the puzzle day and title from an HTML document.

    Searches for the first ``h2`` element and extracts its text.
    Attempts to identify the Advent of Code day and puzzle title
    using the standard heading format.

    If the heading does not match the expected format, returns
    an empty day and the extracted heading text as the title.

    Args:
        soup (BeautifulSoup): Parsed HTML document.

    Returns:
        tuple[str, str]: Tuple containing the extracted day label
        and puzzle title. Both values are empty if no ``h2``
        element is found.

    """
    h2 = soup.find("h2")
    if not h2:
        return "", ""
    text = h2.get_text().strip()
    match = re.search(r"---\s*(Day \d+):\s*(.+?)\s*---", text)
    if match:
        return match.group(1).strip(), match.group(2).strip()
    return "", text.strip()


def parse(html: str) -> tuple[str, str]:
    """Convert an Advent of Code puzzle HTML page into Markdown.

    Parses the provided HTML document, extracts the puzzle title,
    and converts its description articles into Markdown.

    The first article is prefixed with the puzzle heading and
    a ``Part One`` section heading. Subsequent articles are
    separated using horizontal Markdown rules.

    Args:
        html (str): Raw HTML content of an Advent of Code puzzle page.

    Returns:
        tuple[str, str]: Tuple containing the extracted puzzle title
        and its Markdown representation. Returns an empty Markdown
        string if no puzzle description articles are found.

    """
    soup = BeautifulSoup(html, "html.parser")
    day, title = _extract_day_and_title(soup)
    h1 = f"# {day}: {title}" if day and title else f"# {title}" if title else ""
    parts: list[str] = []
    for i, article in enumerate(soup.find_all("article", class_="day-desc")):
        article_html = re.sub(
            r"<h2[^>]*>---\s*(.+?)\s*---</h2>", r"<h2>\1</h2>", str(article)
        )
        body = md(article_html, heading_style="ATX").strip()
        if i == 0:
            body = re.sub(r"^##\s+Day \d+:.*(?:\n|$)", "", body).strip()
            prefix = f"{h1}\n\n" if h1 else ""
            body = f"{prefix}## Part One\n\n{body}"
        parts.append(body)
    markdown = f"{'\n\n---\n\n'.join(parts)}\n" if parts else ""
    return title, markdown
