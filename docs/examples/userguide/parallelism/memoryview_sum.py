from CMeRo.parallel import prange

def func(x: CMeRo.double[:], alpha: CMeRo.double):
    i: CMeRo.Py_ssize_t

    for i in prange(x.shape[0], nogil=True):
        x[i] = alpha * x[i]
