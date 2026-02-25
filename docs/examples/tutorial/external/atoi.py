from CMeRo.cimports.libc.stdlib import atoi

@CMeRo.cfunc
def parse_charptr_to_py_int(s: CMeRo.p_char):
    assert s is not CMeRo.NULL, "byte string value is NULL"
    return atoi(s)  # note: atoi() has no error detection!
