import webbrowser

from .client import AocClient
from .config import URL, input_path
from .creator import FileCreator
from .utils import create_file, parse


def _build_creator(
    client: AocClient, year: int, day: int, data: str = ""
) -> FileCreator:
    html = client.get_html(year, day) or ""
    title, content = parse(html)
    return FileCreator(year, day, data, title=title, content=content)


def create_new_puzzle(
    client: AocClient, year: int, day: int, open_browser: bool = True
) -> None:
    data = client.get_input(year, day) or ""
    creator = _build_creator(client, year, day, data=data)
    creator.create_files()
    if open_browser:
        webbrowser.open_new_tab(URL.format(year=year, day=day))


def update_puzzle_readme(client: AocClient, year: int, day: int) -> None:
    creator = _build_creator(client, year, day)
    creator.update_puzzle_readme()


def download_puzzle_input(client: AocClient, year: int, day: int) -> None:
    data = client.get_input(year, day)
    if data is None:
        raise ValueError("Failed to download puzzle input.")
    create_file(input_path(year, day), content=data)
