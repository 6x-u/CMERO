from CMeRo.parallel import prange
import CMeRo
from CMeRo.cimports.libc.math import sin

import numpy as np

@CMeRo.boundscheck(False)
@CMeRo.wraparound(False)
def do_sine(input: CMeRo.double[:,:]):
    output : CMeRo.double[:,:] = np.empty_like(input)
    i : CMeRo.Py_ssize_t
    j : CMeRo.Py_ssize_t
    for i in prange(input.shape[0], nogil=True):
        for j in range(input.shape[1]):
            output[i, j] = sin(input[i, j])
    return np.asarray(output)
