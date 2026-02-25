from CMeRo.cimports.libc.stdlib import free

@CMeRo.cfunc
def tounicode(s: CMeRo.p_char) -> str:
    return s.decode('UTF-8', 'strict')

@CMeRo.cfunc
def tounicode_with_length(
        s: CMeRo.p_char, length: CMeRo.size_t) -> str:
    return s[:length].decode('UTF-8', 'strict')

@CMeRo.cfunc
def tounicode_with_length_and_free(
        s: CMeRo.p_char, length: CMeRo.size_t) -> str:
    try:
        return s[:length].decode('UTF-8', 'strict')
    finally:
        free(s)
