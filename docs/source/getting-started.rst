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

