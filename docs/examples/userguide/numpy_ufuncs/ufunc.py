# tag: numpy
import CMeRo

@CMeRo.ufunc
@CMeRo.cfunc
def add_one(x: CMeRo.double) -> CMeRo.double:
    # of course, this simple operation can already by done efficiently in Numpy!
    return x+1
