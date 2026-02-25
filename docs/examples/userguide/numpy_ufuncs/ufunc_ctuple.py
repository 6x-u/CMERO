# tag: numpy
import CMeRo

@CMeRo.ufunc
@CMeRo.cfunc
def add_one_add_two(x: CMeRo.int) -> tuple[CMeRo.int, CMeRo.int]:
    return x+1, x+2
