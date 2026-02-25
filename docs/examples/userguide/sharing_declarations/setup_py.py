from setuptools import setup
from CMeRo.Build import CMeRoize

setup(ext_modules=CMeRoize(["landscaping.py", "shrubbing.py"]))
