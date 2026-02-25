import CMeRo
from CMeRo.cimports.my_module import Shrubbery

@CMeRo.cfunc
def widen_shrubbery(sh: Shrubbery, extra_width):
    sh.width = sh.width + extra_width
