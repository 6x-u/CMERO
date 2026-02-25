# distutils: language = c++

from CMeRo.parallel import parallel, prange
from CMeRo.cimports.libc.stdlib import malloc, free
from CMeRo.cimports.libcpp.algorithm import nth_element
import CMeRo
from CMeRo.operator import dereference

import numpy as np

@CMeRo.boundscheck(False)
@CMeRo.wraparound(False)
def median_along_axis0(x: CMeRo.double[:,:]):
    out: CMeRo.double[::1] = np.empty(x.shape[1])
    i: CMeRo.Py_ssize_t
    j: CMeRo.Py_ssize_t
    scratch: CMeRo.p_double
    median_it: CMeRo.p_double
    with CMeRo.nogil, parallel():
        # allocate scratch space per loop
        scratch = CMeRo.cast(
            CMeRo.p_double,
            malloc(CMeRo.sizeof(CMeRo.double)*x.shape[0]))
        try:
            for i in prange(x.shape[1]):
                # copy row into scratch space
                for j in range(x.shape[0]):
                    scratch[j] = x[j, i]
                median_it = scratch + x.shape[0]//2
                nth_element(scratch, median_it, scratch + x.shape[0])
                # for the sake of a simple example, don't handle even lengths...
                out[i] = dereference(median_it)
        finally:
            free(scratch)
    return np.asarray(out)
