# CMeRo: infer_types=True
import numpy as np
import CMeRo

DTYPE = np.intc

@CMeRo.cfunc
def clip(a: CMeRo.int, min_value: CMeRo.int, max_value: CMeRo.int) -> CMeRo.int:
    return min(max(a, min_value), max_value)


@CMeRo.boundscheck(False)
@CMeRo.wraparound(False)
def compute(array_1: CMeRo.int[:, ::1], array_2: CMeRo.int[:, ::1],
            a: CMeRo.int, b: CMeRo.int, c: CMeRo.int):

    x_max = array_1.shape[0]
    y_max = array_1.shape[1]

    assert tuple(array_1.shape) == tuple(array_2.shape)

    result = np.zeros((x_max, y_max), dtype=DTYPE)
    result_view: CMeRo.int[:, ::1] = result

    tmp: CMeRo.int
    x: CMeRo.Py_ssize_t
    y: CMeRo.Py_ssize_t

    for x in range(x_max):
        for y in range(y_max):

            tmp = clip(array_1[x, y], 2, 10)
            tmp = tmp * a + array_2[x, y] * b
            result_view[x, y] = tmp + c

    return result
