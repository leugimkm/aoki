# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

import sys
import tomllib
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT_DIR / "src"))

with (ROOT_DIR / "pyproject.toml").open("rb") as pyproject_file:
    pyproject_data = tomllib.load(pyproject_file)


project = 'AoKI'
copyright = "2026 - %Y, Miguel Kanashiro"
author = 'Miguel Kanashiro'
version = release = pyproject_data["project"]["version"]

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    "sphinx.ext.autodoc",
    'sphinx.ext.autosummary',
    "sphinx.ext.napoleon",
    "sphinx.ext.todo",
    "sphinx_copybutton",
]
autosummary_generate = True
autodoc_default_options = {
    "members": True,
    "show-inheritance": True,
    "undoc-members": True,
    "imported-members": False,
}
templates_path = ['_templates']
suppress_warnings = ["ref.python"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]
todo_include_todos = True
napoleon_google_docstring = True
language = "en"

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'alabaster'
html_static_path = []
html_copy_source = False
html_show_sourcelink = False
html_show_sphinx = False
