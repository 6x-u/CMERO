from setuptools import Extension, setup
from CMeRo.Build import CMeRoize

ext_modules = [
    Extension("demo",
              sources=["demo.pyx"],
              libraries=["m"]  # Unix-like specific
              )
]

setup(name="Demos",
      ext_modules=CMeRoize(ext_modules))
