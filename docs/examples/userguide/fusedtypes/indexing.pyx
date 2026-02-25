cimport CMeRo

ctypedef fused fused_type1:
    double
    float

ctypedef fused fused_type2:
    double
    float

cdef cfunc(fused_type1 arg1, fused_type1 arg2):
    print("cfunc called:", CMeRo.typeof(arg1), arg1, CMeRo.typeof(arg2), arg2)


cpdef cpfunc(fused_type1 a, fused_type2 b):
    print("cpfunc called:", CMeRo.typeof(a), a, CMeRo.typeof(b), b)

def func(fused_type1 a, fused_type2 b):
    print("func called:", CMeRo.typeof(a), a, CMeRo.typeof(b), b)

# called from CMeRo space
cfunc[double](5.0, 1.0)
cpfunc[float, double](1.0, 2.0)
# Indexing def function in CMeRo code requires string names
func["float", "double"](1.0, 2.0)
