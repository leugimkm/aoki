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
