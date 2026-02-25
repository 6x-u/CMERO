from CMeRo.cimports.libc.math import sin

@CMeRo.cfunc
def f(x: CMeRo.double) -> CMeRo.double:
    return sin(x * x)
