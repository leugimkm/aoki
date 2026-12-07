import webbrowser

from .client import AocClient
from .config import AocConfig
from .creator import FileCreator
from .utils import create_file, parse


def _build_creator(
    config: AocConfig, client: AocClient, year: int, day: int, data: str = ""
) -> FileCreator:
    html = client.get_html(year, day) or ""
    title, content = parse(html)
    return FileCreator(config, year, day, data, title=title, content=content)


def new_puzzle(
    config: AocConfig, client: AocClient, year: int, day: int, open_browser: bool = True
) -> None:
    data = client.get_input(year, day) or ""
    creator = _build_creator(config, client, year, day, data=data)
    creator.create_files()
    if open_browser:
        webbrowser.open_new_tab(config.get_url(year, day))


def update_readme(config: AocConfig, client: AocClient, year: int, day: int) -> None:
    creator = _build_creator(config, client, year, day)
    creator.puzzle_readme()


def download_input(config: AocConfig, client: AocClient, year: int, day: int) -> None:
    data = client.get_input(year, day)
    if data is None:
        raise ValueError("Failed to download puzzle input.")
    create_file(config.input_file(year, day), content=data)
