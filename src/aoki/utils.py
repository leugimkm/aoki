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
    instance: T | None = None

    def get() -> T:
        nonlocal instance
        if instance is None:
            instance = factory()
        return instance

    return get


def get_console_width() -> int:
    return get_terminal_size().columns


def _show(text: str, align: str = "right") -> str:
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
    logger.info(_show(text, align))


def get_date() -> tuple[int, int]:
    today = date.today()
    return today.year, today.day


def get_year() -> int:
    return get_date()[0]


def get_day() -> int:
    return get_date()[1]


def get_dirnames(path: str | Path) -> list[str]:
    return [entry.name for entry in Path(path).iterdir() if entry.is_dir()]


def get_data(filename: str | Path) -> list[str]:
    return Path(filename).read_text(encoding="utf-8").splitlines()


def get_test(year: int | str, config: AocConfig) -> list[tuple[str, ...]]:
    return [tuple(s.split(" | ")) for s in get_data(config.expected_answers(int(year)))]


def get_modules(year: str | int, days: int, config: AocConfig) -> dict[int, ModuleType]:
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
    path = Path(filename)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open(mode, encoding="utf-8") as f:
        f.write(content)


def _extract_day_and_title(soup: BeautifulSoup) -> tuple[str, str]:
    h2 = soup.find("h2")
    if not h2:
        return "", ""
    text = h2.get_text().strip()
    match = re.search(r"---\s*(Day \d+):\s*(.+?)\s*---", text)
    if match:
        return match.group(1).strip(), match.group(2).strip()
    return "", text.strip()


def parse(html: str) -> tuple[str, str]:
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
