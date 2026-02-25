from CMeRo.parallel import prange
import CMeRo
from CMeRo.cimports.libc.math import sqrt

@CMeRo.boundscheck(False)
@CMeRo.wraparound(False)
def l2norm(x: CMeRo.double[:]):
    total: CMeRo.double = 0
    i: CMeRo.Py_ssize_t
    for i in prange(x.shape[0], nogil=True):
        total += x[i]*x[i]
    return sqrt(total)
