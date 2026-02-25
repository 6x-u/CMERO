from setuptools import Extension, setup
from CMeRo.Build import CMeRoize

ext_modules = [
    Extension(
        "hello",
        ["hello.pyx"],
        extra_compile_args=['-fopenmp'],
        extra_link_args=['-fopenmp'],
    )
]

setup(
    name='hello-parallel-world',
    ext_modules=CMeRoize(ext_modules),
)
