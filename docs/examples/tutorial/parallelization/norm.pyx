from CMeRo.parallel cimport prange
cimport CMeRo
from libc.math cimport sqrt

@CMeRo.boundscheck(False)
@CMeRo.wraparound(False)
def l2norm(double[:] x):
    cdef double total = 0
    cdef Py_ssize_t i
    for i in prange(x.shape[0], nogil=True):
        total += x[i]*x[i]
    return sqrt(total)
