Contributing
============

First of all, thank you for considering contributing to AoKI!

Whether you're fixing a bug, improving existing functionality, enhancing
documentation, or proposing a new feature, every contribution is welcome.

This guide provides an overview of the development workflow and some
recommendations to help keep the project consistent, maintainable, and reliable.
These guidelines are intended to make collaboration easier, not to impose a
rigid contribution process.

Getting Started
---------------

Requirements
~~~~~~~~~~~~

The following are required for local development:

* `Python <https://www.python.org/>`_ (3.12 or later).
* `uv <https://docs.astral.sh/uv/>`_.
* `Git <https://git-scm.com/>`_.

Development Setup
~~~~~~~~~~~~~~~~~

1. Fork the repository on GitHub.

2. Clone your fork:

   .. code-block:: bash

      git clone https://github.com/<your-username>/aoki.git
      cd aoki

3. Synchronize the development environment:

   .. code-block:: bash

      uv sync

4. Verify that the test suite passes:

   .. code-block:: bash

      uv run pytest -v

Once everything is set up, you're ready to start contributing!

Development Workflow
--------------------

Create a Branch
~~~~~~~~~~~~~~~

We recommend creating a dedicated branch for each contribution:

.. code-block:: bash

   git checkout -b feature/my-feature

For consistency, the following branch naming conventions are suggested:

* ``feature/description`` for new features.
* ``fix/description`` for bug fixes.
* ``docs/description`` for documentation changes.
* ``refactor/description`` for code improvements.
* ``test/description`` for test-related changes.

These conventions are optional. Feel free to use a naming scheme that best fits
your workflow.

Make Your Changes
~~~~~~~~~~~~~~~~~

When implementing changes, we recommend keeping the following practices in mind:

* Keep changes focused and avoid unrelated modifications.
* Follow the existing project structure and coding conventions whenever possible.
* Prefer simple, readable, and maintainable solutions.
* Add or update tests when behavior changes.
* Update documentation whenever user-facing behavior changes.

Run Tests
~~~~~~~~~

Before submitting your contribution, we recommend running the complete test suite:

.. code-block:: bash

   uv run pytest -v

Please make a reasonable effort to ensure that existing tests pass and that new
functionality or bug fixes include appropriate test coverage.

If a test fails, please investigate whether the failure is related to your
changes and mention any known issues in your pull request.

Commit Your Changes
~~~~~~~~~~~~~~~~~~~

We recommend using clear and descriptive commit messages. Conventional Commits
is one possible format:

.. code-block:: text

   feat: add support for custom workspace paths
   fix: handle missing puzzle inputs
   docs: improve installation instructions
   test: cover workspace initialization
   refactor: simplify configuration loading

This format is entirely optional. Feel free to follow your preferred
commit message conventions.

Submit a Pull Request
~~~~~~~~~~~~~~~~~~~~~

When your changes are ready, push your branch to your fork:

.. code-block:: bash

   git push origin feature/my-feature

Then open a pull request against the ``main`` branch of the original repository.

To help reviewers understand your contribution, we recommend including:

* A clear description of the changes.
* The motivation behind the changes.
* Relevant issue references, if applicable.
* Testing performed and its results.

Whenever possible, keep pull requests focused and reasonably small.

Code Guidelines
---------------

The following are general recommendations for maintaining code quality and
consistency:

* **Scope and clarity:** Prefer focused implementations and avoid unnecessary
  complexity.
* **Consistency:** Whenever possible, follow existing naming conventions,
  formatting, and architectural patterns.
* **Compatibility:** Keep changes compatible with the Python versions supported
  by the project, as specified in
  `pyproject.toml <https://github.com/leugimkm/aoki/blob/main/pyproject.toml>`_.
* **Error handling:** Handle expected errors appropriately and provide useful
  error messages.
* **Configuration:** Preserve existing configuration behavior and workspace
  safety guarantees.
* **Testing:** Prefer automated tests and include appropriate coverage when
  introducing or modifying functionality.
* **Documentation:** Keep the README and relevant documentation up to date
  when user-facing behavior changes.

These guidelines are intended as recommendations rather than strict
requirements. Alternative approaches are welcome when they provide a clear
benefit to the project.

For significant architectural changes or modifications to the CLI, we recommend
opening an issue first to discuss the proposal.

Reporting Issues
----------------

Found a bug or have an idea for improvement? Feel free to open a
`GitHub issue <https://github.com/leugimkm/aoki/issues>`_.

When reporting a bug, providing the following information can help us
investigate it:

* A clear description of the problem.
* Steps to reproduce it.
* Expected and actual behavior.
* Relevant error messages or traceback.
* Python and AoKI versions, when applicable.

For feature requests, describe the use case and explain why the proposed
functionality would be useful.

The more context you provide, the easier it will be to understand and address
the issue.

Questions and Discussions
-------------------------

If you're unsure about an implementation or would like feedback on a proposed
change, feel free to open an
`issue <https://github.com/leugimkm/aoki/issues>`_ to discuss it.

For larger changes, discussing the idea beforehand can help avoid unnecessary
work and ensure that the proposed approach aligns with the project's direction.

Smaller contributions and straightforward bug fixes generally don't require
prior discussion.

----

Thank you for helping make AoKI better!
