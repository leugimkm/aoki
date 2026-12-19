.. toctree::
   :maxdepth: 2
   :caption: Contents:
   :hidden:

   modules

===============================
AoKI - Advent of Kode Interface
===============================

.. image:: https://img.shields.io/pypi/v/aoki
   :alt: PyPI version

.. image:: https://img.shields.io/pypi/pyversions/aoki
   :alt: Python versions

.. image:: https://github.com/leugimkm/aoki/actions/workflows/ci.yml/badge.svg
   :alt: CI status

.. image:: https://img.shields.io/maintenance/yes/2026
   :alt: Maintenance status

.. image:: https://img.shields.io/badge/license-MIT-green
   :alt: MIT License

.. image:: https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json
   :alt: uv

.. code-block:: text

       ▄░░░ ▀▀░░░▄ ▄░░░ ▀▀░░░▄ ░░░░   ░░░░ ▀░░░░▀
       ▒▒▒▒ ▄▄▒▒▒▒ ▒▒▒▒   ▒▒▒▒ ▒▒▒▒ ▄▄▒▒█   ▒▒▒▒
       ▓▓▓▓   ▓▓▓▓ ▓▓▓▓   ▓▓▓▓ ▓▓▓▓   ▓▓▓▌  ▓▓▓▓
       ████   ████ ▀███▄▄▄███▀ ████   ████ ▄████▄

**A command-line toolkit for automating Advent of Code workflows.**

``aoki`` provides a unified command-line interface (CLI) for managing
`Advent of Code <https://adventofcode.com>`_ workspaces, initializing puzzles,
downloading personalized inputs, running solutions, and verifying answers.

Focus on solving puzzles. Let ``aoki`` handle the workflow.

Getting Started
===============

Requirements
------------

* `Python <https://www.python.org/>`_ version compatible with ``pyproject.toml`` (3.12 or later).
* `uv <https://docs.astral.sh/uv/>`_ or ``pip``.
* An `Advent of Code <https://adventofcode.com>`_ account and session cookie.

Installation
------------

``aoki`` is distributed through `PyPI <https://pypi.org/project/aoki/>`_.
Using a virtual environment is recommended to keep dependencies isolated.

Using uv (recommended)
~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   uv init --bare && uv add aoki

.. tip::

   Alternatively, install ``aoki`` as an isolated CLI tool
   (``uv tool install aoki``) or run ``aoki`` directly in an ephemeral
   environment (``uvx aoki [command] [arguments]``) without installing.

Using pip
~~~~~~~~~

* Create a virtual environment: ``python -m venv .venv``.
* Activate the virtual environment:

  * Linux/macOS: ``source .venv/bin/activate``.
  * Windows: ``.venv\Scripts\activate``.

* Then execute:

  .. code-block:: bash

     python -m pip install aoki

Initialize the workspace
------------------------

Navigate to the directory where you want your Advent of Code workspace
and run:

.. code-block:: bash

   aoki init

This initializes the workspace by creating:

* ``.aoki/settings.toml``: workspace configuration (``settings.toml``).
* ``.env``: environment variables.
* ``data/``: puzzle inputs, descriptions, samples and expected answers.
* ``solutions/``: solution modules organized by year and day.
* ``README.md``: workspace documentation with privacy notes and a dynamic
  year index.

.. important::

   ``aoki init`` must be executed once per workspace; most commands require
   an initialized workspace.

.. code-block:: text

   <workspace>/
   ├── .aoki/
   │   └── settings.toml
   ├── .env
   ├── README.md
   ├── data/
   │   ├── <yyyy>/
   │   │   ├── inputs/
   │   │   │   ├── <dd>.in
   │   │   │   └── ...
   │   │   ├── readmes/
   │   │   │   ├── <dd>.md
   │   │   │   └── ...
   │   │   └── samples/
   │   │       ├── <dd>.in
   │   │       └── ...
   │   ├── ...
   │   └── tests/
   │       ├── <YYYY>.in
   │       └── ...
   └── solutions/
       ├── <yyyy>/
       │   ├── day_<dd>.py
       │   ├── ...
       │   └── README.md
       └── ...

Actual files and directories depend on the initialized puzzles and configuration.

.. important::

   ``data/`` stores personal inputs, puzzle descriptions, sample inputs, and
   expected answers. Keep ``data/`` in a private repository, a private Git
   submodule, or exclude it from version control entirely
   (see the Advent of Code `FAQ <https://adventofcode.com/about#faq_copying>`_).

Configuration
=============

Configure your session cookie
-----------------------------

* Log in to **Advent of Code** and open browser Developer Tools.
* Under **Application** (or **Storage**), open **Cookies** for
  ``https://adventofcode.com``.
* Copy the ``session`` cookie value and add it to ``.env`` in the workspace
  root:

  .. code-block:: bash

     AOC_COOKIE="...your session cookie"

.. important::

   Keep ``.env`` private and never commit your session cookie.

Settings
--------

Configuration values are loaded from ``.aoki/settings.toml`` and merged with
the package defaults. Paths resolving outside the workspace are rejected.

.. code-block:: toml

   [defaults]
   solutions = "solutions"
   data = "data"
   inputs = "inputs"
   readmes = "readmes"
   samples = "samples"
   tests = "tests"

   [files]
   readme = "README.md"

   [cli]
   old_start_year = 2015
   old_max_day = 25
   start_year = 2025
   max_day = 12

   [client]
   user_agent = "github.com/leugimkm/aoki"
   rate_limit = 3.0
   retries = 3
   timeout = 15.0
   backoff = 1.0

* ``defaults.solutions`` (``solutions``) sets the base directory for solution
  modules and per-year ``README.md`` indexes.
* ``defaults.data`` (``data``) sets the base directory for inputs, puzzle
  readmes, samples, and expected answers.
* ``defaults.samples`` (``samples``) resolves per puzzle as
  ``data/<yyyy>/samples/<dd>.in`` for sample runs (``-t``).
* ``defaults.tests`` (``tests``) resolves as ``data/tests/<yyyy>.in``
  for expected answers (``-s``).
* ``cli.max_day`` (``12``) applies from ``start_year`` (``2025``) onward;
  earlier years use ``old_max_day`` (``25``).

Usage
=====

Initialize a puzzle
-------------------

Create the solution module and retrieve the corresponding puzzle resources:

.. code-block:: bash

   aoki -n

* Creates ``solutions/<yyyy>/day_<dd>.py``,
  ``data/<yyyy>/samples/<dd>.in`` and ``data/tests/<yyyy>.in`` only if missing.
* Writes or updates ``data/<yyyy>/inputs/<dd>.in`` and
  ``data/<yyyy>/readmes/<dd>.md``.
* Adds or updates the entry in ``solutions/<yyyy>/README.md`` and syncs the
  workspace ``README.md`` index.

Generated solution template:

.. code-block:: python

   def _parse(data):
       return


   def part_one(data):
       data = _parse(data)


   def part_two(data):
       data = _parse(data)

Run solutions
-------------

Run using sample input
~~~~~~~~~~~~~~~~~~~~~~

Place sample puzzle data in ``data/<yyyy>/samples/<dd>.in``, then run:

.. code-block:: bash

   aoki -t

Run using downloaded input
~~~~~~~~~~~~~~~~~~~~~~~~~~

Execute a solution using your personalized puzzle input:

.. code-block:: bash

   aoki -r

Run a specific puzzle
~~~~~~~~~~~~~~~~~~~~~

Pass the year (``yyyy``) and day (``dd``) as positional arguments:

.. code-block:: bash

   aoki 2022 4

This executes the solution for December 4th, 2022. You can also combine
``<yyyy> <dd>`` with action flags such as ``-n``, ``-u``, or ``-d`` when
targeting a specific puzzle. Only one action flag can be used at a time.

Verify puzzle answers
~~~~~~~~~~~~~~~~~~~~~

Expected answers for each year are stored in ``data/tests/<yyyy>.in``,
with one line per puzzle using ``|`` to separate ``part_one`` and
``part_two``:

.. code-block:: text

   <part_one_answer> | <part_two_answer>

Example:

.. code-block:: text

   142 | 281
   10 | 20

Add your expected answers to ``data/tests/<yyyy>.in`` and run the verification
suite to validate puzzle solutions:

.. code-block:: bash

   aoki -s

This verifies both puzzle parts across the configured solutions for the
selected year.

Command reference
-----------------

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Command
     - Description
   * - ``aoki init``
     - Initialize workspace and configuration
   * - ``aoki -n``
     - Create puzzle files, download input, and open puzzle page
   * - ``aoki -t``
     - Run solution with sample data
   * - ``aoki -r``
     - Run solution with downloaded puzzle input
   * - ``aoki -a``
     - Run all available solutions for the selected year
   * - ``aoki -d``
     - Download puzzle input
   * - ``aoki -u``
     - Update or regenerate puzzle README file
   * - ``aoki -s``
     - Verify solutions against expected answers
   * - ``aoki -h``
     - Show CLI help message and exit
   * - ``aoki <yyyy> <dd>``
     - Run a specific puzzle (year and day)

Project Structure
=================

.. code-block:: text

   .
   ├── .gitignore
   ├── docs/
   ├── src/
   │   └── aoki/
   │       ├── __init__.py
   │       ├── __main__.py
   │       ├── base.py
   │       ├── client.py
   │       ├── config.py
   │       ├── creator.py
   │       ├── models.py
   │       ├── templates
   │       │   └── settings.toml
   │       ├── test.py
   │       ├── utils.py
   │       ├── workflow.py
   │       └── workspace.py
   ├── tests/
   │   ├── conftest.py
   │   ├── test_base.py
   │   ├── test_client.py
   │   ├── test_config.py
   │   ├── test_creator.py
   │   ├── test_main.py
   │   ├── test_models.py
   │   ├── test_test.py
   │   ├── test_utils.py
   │   ├── test_workflow.py
   │   └── test_workspace.py
   ├── LICENSE
   ├── pyproject.toml
   ├── README.md
   └── uv.lock

Contributing
============

Contributions are welcome! Whether you're fixing a bug, improving existing
functionality, enhancing documentation, or proposing a new feature, your help
is appreciated.

Before contributing, please read our
`Contributing Guide <https://github.com/leugimkm/aoki/blob/main/CONTRIBUTING.md>`_
for development setup, guidelines, and pull request instructions.

License
=======

This project is licensed under the terms of the
`MIT License <https://github.com/leugimkm/aoki/blob/main/LICENSE>`_.
