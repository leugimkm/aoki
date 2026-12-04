from dataclasses import dataclass, field
from pathlib import Path

import pytest

from aoc import workflow as workflow_mod
from aoc.workflow import (
    _build_creator,
    create_new_puzzle,
    download_puzzle_input,
    update_puzzle_readme,
)


@dataclass
class FakeClient:
    html: str | None = "<html><h2>--- Day 1: Historian Hysteria ---</h2></html>"
    puzzle_input: str | None = "100\n200\n"
    calls: list[tuple[str, int, int]] = field(default_factory=list)

    def get_html(self, year: int, day: int) -> str | None:
        self.calls.append(("get_html", year, day))
        return self.html

    def get_input(self, year: int, day: int) -> str | None:
        self.calls.append(("get_input", year, day))
        return self.puzzle_input


@dataclass
class FakeCreator:
    year: int
    day: int
    data: str
    title: str = ""
    content: str = ""
    actions: list[str] = field(default_factory=list)

    def create_files(self) -> None:
        self.actions.append("create_files")

    def puzzle_readme(self) -> None:
        self.actions.append("puzzle_readme")


def test_build_creator_parses_html_and_passes_fields(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    created: list[FakeCreator] = []

    def fake_file_creator(
        year: int, day: int, data: str, title: str = "", content: str = ""
    ) -> FakeCreator:
        c = FakeCreator(year, day, data, title=title, content=content)
        created.append(c)
        return c

    monkeypatch.setattr(workflow_mod, "FileCreator", fake_file_creator)
    monkeypatch.setattr(
        workflow_mod,
        "parse",
        lambda html: ("Historian Hysteria", "# Day 1: Historian Hysteria\n"),
    )
    client = FakeClient(html="<article>...</article>")
    creator = _build_creator(client, 2025, 1, data="input_data")  # type: ignore
    assert client.calls == [("get_html", 2025, 1)]
    assert len(created) == 1
    assert creator is created[0]
    assert creator.year == 2025
    assert creator.day == 1
    assert creator.data == "input_data"
    assert creator.title == "Historian Hysteria"
    assert creator.content == "# Day 1: Historian Hysteria\n"


def test_create_new_puzzle_opens_browser_by_default(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    opened_urls: list[str] = []
    created: list[FakeCreator] = []

    def fake_file_creator(
        year: int, day: int, data: str, title: str = "", content: str = ""
    ) -> FakeCreator:
        c = FakeCreator(year, day, data, title=title, content=content)
        created.append(c)
        return c

    monkeypatch.setattr(workflow_mod, "FileCreator", fake_file_creator)
    monkeypatch.setattr(workflow_mod, "parse", lambda html: ("Title", "Body"))
    monkeypatch.setattr(
        workflow_mod,
        "puzzle_url",
        lambda year, day: f"https://adventofcode.com/{year}/day/{day}",
    )
    monkeypatch.setattr(
        workflow_mod.webbrowser, "open_new_tab", lambda url: opened_urls.append(url)
    )
    client = FakeClient(html="<html/>", puzzle_input="line1\n")
    create_new_puzzle(client, 2025, 2)  # type: ignore
    assert client.calls == [("get_input", 2025, 2), ("get_html", 2025, 2)]
    assert created[0].data == "line1\n"
    assert created[0].actions == ["create_files"]
    assert opened_urls == ["https://adventofcode.com/2025/day/2"]


def test_create_new_puzzle_skips_browser_when_disabled_and_handles_none(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    opened_urls: list[str] = []
    created: list[FakeCreator] = []

    def fake_file_creator(
        year: int, day: int, data: str, title: str = "", content: str = ""
    ) -> FakeCreator:
        c = FakeCreator(year, day, data, title=title, content=content)
        created.append(c)
        return c

    monkeypatch.setattr(workflow_mod, "FileCreator", fake_file_creator)
    monkeypatch.setattr(workflow_mod, "parse", lambda html: ("", ""))
    monkeypatch.setattr(
        workflow_mod.webbrowser, "open_new_tab", lambda url: opened_urls.append(url)
    )
    client = FakeClient(html=None, puzzle_input=None)
    create_new_puzzle(client, 2025, 3, open_browser=False)  # type: ignore
    assert created[0].data == ""
    assert created[0].actions == ["create_files"]
    assert opened_urls == []


def test_update_puzzle_readme_calls_creator_puzzle_readme(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    created: list[FakeCreator] = []

    def fake_file_creator(
        year: int, day: int, data: str, title: str = "", content: str = ""
    ) -> FakeCreator:
        c = FakeCreator(year, day, data, title=title, content=content)
        created.append(c)
        return c

    monkeypatch.setattr(workflow_mod, "FileCreator", fake_file_creator)
    monkeypatch.setattr(workflow_mod, "parse", lambda html: ("Day Title", "New MD\n"))
    client = FakeClient(html="<html/>")
    update_puzzle_readme(client, 2025, 4)  # type: ignore
    assert client.calls == [("get_html", 2025, 4)]
    assert len(created) == 1
    assert created[0].data == ""
    assert created[0].title == "Day Title"
    assert created[0].content == "New MD\n"
    assert created[0].actions == ["puzzle_readme"]


def test_download_puzzle_input_writes_file(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    target = tmp_path / "05.in"
    monkeypatch.setattr(workflow_mod, "puzzle_input", lambda year, day: str(target))
    client = FakeClient(puzzle_input="10\n20\n30\n")
    download_puzzle_input(client, 2025, 5)  # type: ignore
    assert client.calls == [("get_input", 2025, 5)]
    assert target.read_text(encoding="utf-8") == "10\n20\n30\n"


def test_download_puzzle_input_raises_when_none(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(
        workflow_mod, "puzzle_input", lambda year, day: "/tmp/unused.in"
    )
    client = FakeClient(puzzle_input=None)
    with pytest.raises(ValueError, match="Failed to download puzzle input."):
        download_puzzle_input(client, 2025, 5)  # type: ignore
