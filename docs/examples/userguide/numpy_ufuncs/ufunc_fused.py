# tag: numpy
import CMeRo

@CMeRo.ufunc
@CMeRo.cfunc
def generic_add_one(x: CMeRo.numeric) -> CMeRo.numeric:
    return x+1
