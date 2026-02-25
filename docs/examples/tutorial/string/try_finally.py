from CMeRo.cimports.libc.stdlib import free
from CMeRo.cimports.c_func import c_call_returning_a_c_string

py_string = CMeRo.declare(bytes)
c_string = CMeRo.declare(CMeRo.p_char, c_call_returning_a_c_string())
try:
    py_string = c_string
finally:
    free(c_string)
