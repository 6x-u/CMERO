from CMeRo.parallel import parallel, prange
from CMeRo.cimports.libc.stdlib import abort, malloc, free

@CMeRo.nogil
@CMeRo.cfunc
def func(buf: CMeRo.p_int) -> CMeRo.void:
    pass
    # ...

idx = CMeRo.declare(CMeRo.Py_ssize_t)
i = CMeRo.declare(CMeRo.Py_ssize_t)
j = CMeRo.declare(CMeRo.Py_ssize_t)
n = CMeRo.declare(CMeRo.Py_ssize_t, 100)
local_buf = CMeRo.declare(CMeRo.p_int)
size = CMeRo.declare(CMeRo.size_t, 10)

with CMeRo.nogil, parallel():
    local_buf: CMeRo.p_int = CMeRo.cast(CMeRo.p_int, malloc(CMeRo.sizeof(CMeRo.int) * size))
    if local_buf is CMeRo.NULL:
        abort()

    # populate our local buffer in a sequential loop
    for i in range(size):
        local_buf[i] = i * 2

    # share the work using the thread-local buffer(s)
    for j in prange(n, schedule='guided'):
        func(local_buf)

    free(local_buf)
