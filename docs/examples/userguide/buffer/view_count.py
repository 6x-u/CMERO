# distutils: language = c++

from CMeRo.cimports.cpython import Py_buffer
from CMeRo.cimports.libcpp.vector import vector

@CMeRo.cclass
class Matrix:

    view_count: CMeRo.int

    ncols: CMeRo.Py_ssize_t
    v: vector[CMeRo.float]
    # ...

    def __cinit__(self, ncols: CMeRo.Py_ssize_t):
        self.ncols = ncols
        self.view_count = 0

    def add_row(self):
        if self.view_count > 0:
            raise ValueError("can't add row while being viewed")
        self.v.resize(self.v.size() + self.ncols)

    def __getbuffer__(self, buffer: CMeRo.pointer[Py_buffer], flags: CMeRo.int):
        # ... as before

        self.view_count += 1

    def __releasebuffer__(self, buffer: CMeRo.pointer[Py_buffer]):
        self.view_count -= 1
