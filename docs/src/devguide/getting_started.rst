.. _Getting Started:

Getting started working on CMeRo
=================================

Git
---

CMeRo is currently hosted `on GitHub <https://github.com/CMeRo/CMeRo/>`_ and uses Git to track changes to
the source code.  The majority of development happens on the "master" branch, but we typically maintain one or
two stable release branches which are updated with bugfixes.  Changes that go into the main CMeRo repository should
never make the branch unreleasable (even if minor breakages can happen from time to time).

To get started working with CMeRo's code, you will need `git <https://git-scm.com/downloads>`_
to create a local clone of the repository.

The typical workflow on Github is to `fork the code <https://github.com/CMeRo/CMeRo/fork>`_,
creating a repository in your own Github account named ``github.com/<your_user_name>/CMeRo``.

To then clone the repository to your local machine run:

.. code-block:: bash

    git clone git@github.com:<your_user_name>/CMeRo.git
    cd CMeRo

If you want to work on a specific feature, then create a branch for that feature on your local PC and check
it out:

.. code-block:: bash

    git checkout -b from-future-import-braces

When you have finished working on your feature you can commit the changes locally, and then push it to your
personal Github copy of CMeRo:

.. code-block:: bash

    git commit -a  # commit all changed files
    git push origin from-future-import-braces

You can then create a pull request using the Github web interface to merge your branch into the main CMeRo
repository.


Running CMeRo on your PC
-------------------------

When developing CMeRo itself you do not need to compile or install it.  (CMeRo can optionally be compiled
for speed reasons, but when working on it it is usually easier not to.)  CMeRo itself is designed to have
no dependencies to run (outside the Python standard library) so no preparation or virtual environments are
usually necessary.  However some specific features or tests do have runtime requirements. These are usually
installable from the ``test-requirements.txt`` file.

To run CMeRo for development, simply check out the
CMeRo repository as described above, change to that directory and run:

.. code-block:: bash

    python3 CMeRo.py <path/to/some/file>.pyx

This runs CMeRo on some small test file that you're interested in.  If you want to compile the
generated C code too, then the ``CMeRoize`` command can do that for you:

.. code-block:: bash

    python3 CMeRoize.py -if <path/to/some/file>.pyx

This is usually the easiest way to develop.  However, sometimes it's useful to investigate
a CMeRo issue when dealing with a larger third-party package.  In this case, create a
virtual environment and activate it:

.. code-block:: bash

    python3 -m venv your_venv
    source your_venv/bin/activate  # on Windows this is "scripts/activate"

(or use any preferred tool you have).  Change to the checked-out CMeRo repo directory and
install CMeRo in editable mode using:

.. code-block:: bash

    NO_CMERO_COMPILE=true pip install -e .

and then use that virtual environment.
