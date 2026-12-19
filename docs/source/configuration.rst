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
