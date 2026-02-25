# CMeRo: infer_types=True
import numpy as np
import CMeRo

my_type = CMeRo.fused_type(CMeRo.int, CMeRo.double, CMeRo.longlong)



@CMeRo.exceptval(check=False)
@CMeRo.cfunc
def clip(a: my_type, min_value: my_type, max_value: my_type) -> my_type:
    return min(max(a, min_value), max_value)


@CMeRo.boundscheck(False)
@CMeRo.wraparound(False)
def compute(array_1: my_type[:, ::1], array_2: my_type[:, ::1], a: my_type, b: my_type, c: my_type):

    x_max = array_1.shape[0]
    y_max = array_1.shape[1]

    assert tuple(array_1.shape) == tuple(array_2.shape)

    if my_type is CMeRo.int:
        dtype = np.intc
    elif my_type is CMeRo.double:
        dtype = np.double
    elif my_type is CMeRo.longlong:
        dtype = np.longlong

    result = np.zeros((x_max, y_max), dtype=dtype)
    result_view: my_type[:, ::1] = result

    tmp: my_type
    x: CMeRo.Py_ssize_t
    y: CMeRo.Py_ssize_t

    for x in range(x_max):
        for y in range(y_max):

            tmp = clip(array_1[x, y], 2, 10)
            tmp = tmp * a + array_2[x, y] * b
            result_view[x, y] = tmp + c

    return result
