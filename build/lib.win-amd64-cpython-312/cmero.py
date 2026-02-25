#!/usr/bin/env python3

#
#   CMeRo -- Main Program, generic
#   Developer: MERO:TG@QP4RM
#

try:
    from typing import TYPE_CHECKING
except ImportError:
    TYPE_CHECKING = False

if not TYPE_CHECKING and __name__ == '__main__':

    import os
    import sys

    # Make sure we import the right CMeRo
    cmeropath, _ = os.path.split(os.path.realpath(__file__))
    sys.path.insert(0, cmeropath)

    from CMeRo.Compiler.Main import main
    main(command_line = 1)

else:
    # Void CMeRo.* directives.
    from CMeRo.Shadow import *
    ## and bring in the __version__
    from CMeRo import __version__
    from CMeRo import load_ipython_extension
