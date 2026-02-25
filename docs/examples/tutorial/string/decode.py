from CMeRo.cimports.c_func import get_a_c_string

c_string = CMeRo.declare(CMeRo.p_char, CMeRo.NULL)
length = CMeRo.declare(CMeRo.Py_ssize_t, 0)

# get pointer and length from a C function
get_a_c_string(CMeRo.address(c_string), CMeRo.address(length))

ustring = c_string[:length].decode('UTF-8')
