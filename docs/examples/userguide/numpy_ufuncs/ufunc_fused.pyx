# tag: numpy
cimport CMeRo


@CMeRo.ufunc
cdef CMeRo.numeric generic_add_one(CMeRo.numeric x):
    return x+1
