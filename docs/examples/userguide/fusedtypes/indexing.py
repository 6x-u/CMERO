import CMeRo

fused_type1 = CMeRo.fused_type(CMeRo.double, CMeRo.float)



fused_type2 = CMeRo.fused_type(CMeRo.double, CMeRo.float)


@CMeRo.cfunc
def cfunc(arg1: fused_type1, arg2: fused_type1):
    print("cfunc called:", CMeRo.typeof(arg1), arg1, CMeRo.typeof(arg2), arg2)

@CMeRo.ccall
def cpfunc(a: fused_type1, b: fused_type2):
    print("cpfunc called:", CMeRo.typeof(a), a, CMeRo.typeof(b), b)

def func(a: fused_type1, b: fused_type2):
    print("func called:", CMeRo.typeof(a), a, CMeRo.typeof(b), b)

# called from CMeRo space
cfunc[CMeRo.double](5.0, 1.0)
cpfunc[CMeRo.float, CMeRo.double](1.0, 2.0)
# Indexing def functions in CMeRo code requires string names
func["float", "double"](1.0, 2.0)
