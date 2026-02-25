from CMeRo.cimports.libc.stdlib import free
from CMeRo.cimports.c_func import get_a_c_string


def main():
    c_string: CMeRo.p_char = CMeRo.NULL
    length: CMeRo.Py_ssize_t = 0

    # get pointer and length from a C function
    get_a_c_string(CMeRo.address(c_string), CMeRo.address(length))

    try:
        py_bytes_string = c_string[:length]  # Performs a copy of the data
    finally:
        free(c_string)
