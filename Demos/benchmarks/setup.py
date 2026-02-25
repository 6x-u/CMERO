from distutils.core import setup
from CMeRo.Build import CMeRoize

directives = {
    'optimize.inline_defnode_calls': True
}

setup(
    name='benchmarks',
    ext_modules=CMeRoize("*.py", language_level=3, annotate=True,
                          compiler_directives=directives,
                          exclude=["setup.py"]),
)
