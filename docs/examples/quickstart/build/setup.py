from setuptools import setup
from CMeRo.Build import CMeRoize

setup(
    name='Hello world app',
    ext_modules=CMeRoize("hello.pyx"),
)
