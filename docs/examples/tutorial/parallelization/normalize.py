from CMeRo.parallel import parallel, prange
import CMeRo
from CMeRo.cimports.libc.math import sqrt

@CMeRo.boundscheck(False)
@CMeRo.wraparound(False)
def normalize(x: CMeRo.double[:]):
    i: CMeRo.Py_ssize_t
    total: CMeRo.double = 0
    norm: CMeRo.double
    with CMeRo.nogil, parallel():
        for i in prange(x.shape[0]):
            total += x[i]*x[i]
        norm = sqrt(total)
        for i in prange(x.shape[0]):
            x[i] /= norm
