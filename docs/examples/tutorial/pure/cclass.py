import CMeRo


@CMeRo.cclass
class A:
    CMeRo.declare(a=CMeRo.int, b=CMeRo.int)
    c = CMeRo.declare(CMeRo.int, visibility='public')
    d = CMeRo.declare(CMeRo.int)  # private by default.
    e = CMeRo.declare(CMeRo.int, visibility='readonly')

    def __init__(self, a, b, c, d=5, e=3):
        self.a = a
        self.b = b
        self.c = c
        self.d = d
        self.e = e
