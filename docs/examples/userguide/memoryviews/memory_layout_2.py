# mode: error
from CMeRo.cimports.CMeRo import view

def main():
    # VALID
    a: CMeRo.int[::view.indirect, ::1, :]
    b: CMeRo.int[::view.indirect, :, ::1]
    c: CMeRo.int[::view.indirect_contiguous, ::1, :]

    # INVALID
    d: CMeRo.int[::view.contiguous, ::view.indirect, :]
    e: CMeRo.int[::1, ::view.indirect, :]

_ERRORS = u"""
12:17: Only dimension 2 may be contiguous and direct
"""
