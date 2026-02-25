from CMeRo.cimports.c_func import c_call_returning_a_c_string

c_string = CMeRo.declare(CMeRo.p_char, c_call_returning_a_c_string())
if c_string is CMeRo.NULL:
    ...  # handle error

py_string = CMeRo.declare(bytes, c_string)
