from CMeRo.parallel import prange

@CMeRo.exceptval(-1)
@CMeRo.cfunc
def func(n: CMeRo.Py_ssize_t) -> CMeRo.int:
    i: CMeRo.Py_ssize_t

    for i in prange(n, nogil=True):
        if i == 8:
            with CMeRo.gil:
                raise Exception()
        elif i == 4:
            break
        elif i == 2:
            return i
