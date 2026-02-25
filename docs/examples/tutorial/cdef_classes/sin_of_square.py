from CMeRo.cimports.libc.math import sin

@CMeRo.cclass
class Function:
    @CMeRo.ccall
    def evaluate(self, x: float) -> float:
        return 0

@CMeRo.cclass
class SinOfSquareFunction(Function):
    @CMeRo.ccall
    def evaluate(self, x: float) -> float:
        return sin(x ** 2)
