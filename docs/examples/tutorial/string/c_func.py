from CMeRo.cimports.libc.stdlib import malloc
from CMeRo.cimports.libc.string import strcpy, strlen

hello_world = CMeRo.declare(CMeRo.p_char, 'hello world')
n = CMeRo.declare(CMeRo.Py_ssize_t, strlen(hello_world))

@CMeRo.cfunc
def c_call_returning_a_c_string() -> CMeRo.p_char:
    c_string: CMeRo.p_char = CMeRo.cast(CMeRo.p_char, malloc(
        (n + 1) * CMeRo.sizeof(CMeRo.char)))

    if not c_string:
        return CMeRo.NULL  # malloc failed

    strcpy(c_string, hello_world)
    return c_string

@CMeRo.cfunc
def get_a_c_string(c_string_ptr: CMeRo.pp_char,
                   length: CMeRo.p_Py_ssize_t) -> CMeRo.int:
    c_string_ptr[0] = CMeRo.cast(CMeRo.p_char, malloc(
        (n + 1) * CMeRo.sizeof(CMeRo.char)))

    if not c_string_ptr[0]:
        return -1  # malloc failed

    strcpy(c_string_ptr[0], hello_world)
    length[0] = n
    return 0
