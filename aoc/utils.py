import importlib
import re
import shutil
import sys
from datetime import date
from pathlib import Path
from types import ModuleType

from bs4 import BeautifulSoup
from markdownify import markdownify as md


def get_console_width() -> int:
    return shutil.get_terminal_size().columns


def get_date() -> tuple[int, int]:
    today = date.today()
    return today.year, today.day


def get_year() -> int:
    return date.today().year


def get_day() -> int:
    return date.today().day


def get_dirnames(path: str | Path) -> list[str]:
    return [entry.name for entry in Path(path).iterdir() if entry.is_dir()]


def get_data(filename: str | Path) -> list[str]:
    return Path(filename).read_text(encoding="utf-8").splitlines()


def get_test(year: int | str, dirname: str | Path) -> list[tuple[str, ...]]:
    return [tuple(s.split(" | ")) for s in get_data(Path(dirname) / f"{year}.in")]


def get_modules(
    year: str | int, days: int, dirname: str, module_path: str
) -> list[ModuleType]:
    root = str(Path(__file__).resolve().parent.parent / dirname)
    if root not in sys.path:
        sys.path.insert(0, root)
    return [
        importlib.import_module(module_path.format(year=year, day=day))
        for day in range(1, days + 1)
    ]


def create_file(filename: str | Path, content: str = "", mode="w") -> None:
    path = Path(filename)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open(mode, encoding="utf-8") as f:
        f.write(content)


def extract_day_and_title(soup: BeautifulSoup) -> tuple[str, str]:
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
    day, title = extract_day_and_title(soup)
    heading = f"# {day}: {title}" if day and title else f"# {title}" if title else ""
    parts = []
    for i, article in enumerate(soup.find_all("article", class_="day-desc")):
        article_html = re.sub(
            r"<h2[^>]*>---\s*(.+?)\s*---</h2>", r"<h2>\1</h2>", str(article)
        )
        body = md(article_html, heading_style="ATX").strip()
        if i == 0:
            body = re.sub(r"^##\s+Day \d+:.*(?:\n|$)", "", body).strip()
            prefix = f"{heading}\n\n" if heading else ""
            body = f"{prefix}## Part One\n\n{body}"
        parts.append(body)
    return title, "\n\n---\n\n".join(parts) + "\n" if parts else ""
