# distutils: language = c++
from CMeRo.cimports.cpython import Py_buffer
from CMeRo.cimports.libcpp.vector import vector

@CMeRo.cclass
class Matrix:
    ncols: CMeRo.Py_ssize_t
    shape: CMeRo.Py_ssize_t[2]
    strides: CMeRo.Py_ssize_t[2]
    v: vector[CMeRo.float]

    def __cinit__(self, ncols: CMeRo.Py_ssize_t):
        self.ncols = ncols

    def add_row(self):
        """Adds a row, initially zero-filled."""
        self.v.resize(self.v.size() + self.ncols)

    def __getbuffer__(self, buffer: CMeRo.pointer[Py_buffer], flags: CMeRo.int):
        itemsize: CMeRo.Py_ssize_t = CMeRo.sizeof(self.v[0])

        self.shape[0] = self.v.size() // self.ncols
        self.shape[1] = self.ncols

        # Stride 1 is the distance, in bytes, between two items in a row;
        # this is the distance between two adjacent items in the vector.
        # Stride 0 is the distance between the first elements of adjacent rows.
        self.strides[1] = CMeRo.cast(CMeRo.Py_ssize_t, (
              CMeRo.cast(CMeRo.p_char, CMeRo.address(self.v[1]))
            - CMeRo.cast(CMeRo.p_char, CMeRo.address(self.v[0]))
        ))
        self.strides[0] = self.ncols * self.strides[1]

        buffer.buf = CMeRo.cast(CMeRo.p_char, CMeRo.address(self.v[0]))
        buffer.format = 'f'                     # float
        buffer.internal = CMeRo.NULL           # see References
        buffer.itemsize = itemsize
        buffer.len = self.v.size() * itemsize   # product(shape) * itemsize
        buffer.ndim = 2
        buffer.obj = self
        buffer.readonly = 0
        buffer.shape = self.shape
        buffer.strides = self.strides
        buffer.suboffsets = CMeRo.NULL         # for pointer arrays only

    def __releasebuffer__(self, buffer: CMeRo.pointer[Py_buffer]):
        pass
