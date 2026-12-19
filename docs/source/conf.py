import sys
import tomllib
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT_DIR / "src"))
with (ROOT_DIR / "pyproject.toml").open("rb") as pyproject_file:
    pyproject_data = tomllib.load(pyproject_file)

project = "AoKI"
copyright = "2026 - %Y, Miguel Kanashiro"
author = "Miguel Kanashiro"
version = release = pyproject_data["project"]["version"]
language = "en"

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.autosummary",
    "sphinx.ext.napoleon",
    "sphinx.ext.todo",
    "sphinx_copybutton",
]
templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

todo_include_todos = True
napoleon_google_docstring = True

autosummary_generate = True
autosummary_imported_members = False
autodoc_typehints = "description"

pygments_style = "gruvbox-light"

html_theme = "alabaster"
html_static_path = []
html_copy_source = False
html_show_sourcelink = False
html_show_sphinx = False
html_theme_options = {
    "description": "A CLI toolkit for automating AOC workflows",
    "github_user": "leugimkm",
    "github_repo": "aoki",
    # "base_bg": "#f5f5f4",
    "seealso_bg": "#eff6ff",
    "note_bg": "#eef2ff",
    "tip_bg": "#f7fee7",
    "important_bg": "#faf5ff",
    "pre_bg": "#f5f5f4",
}
