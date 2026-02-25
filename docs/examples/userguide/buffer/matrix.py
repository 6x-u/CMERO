# distutils: language = c++

from CMeRo.cimports.libcpp.vector import vector

@CMeRo.cclass
class Matrix:
    ncols: CMeRo.uint
    v: vector[CMeRo.float]

    def __cinit__(self, ncols: CMeRo.uint):
        self.ncols = ncols

    def add_row(self):
        """Adds a row, initially zero-filled."""
        self.v.resize(self.v.size() + self.ncols)
