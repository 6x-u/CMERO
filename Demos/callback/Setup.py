from distutils.core import setup
from distutils.extension import Extension
from CMeRo.Build import CMeRoize

setup(
    name = 'callback',
    ext_modules=CMeRoize([
        Extension("cheese", ["cheese.pyx", "cheesefinder.c"]),
    ]),
)
