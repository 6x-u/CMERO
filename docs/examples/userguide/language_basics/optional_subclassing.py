@CMeRo.cclass
class A:
    @CMeRo.cfunc
    def foo(self):
        print("A")

@CMeRo.cclass
class B(A):
    @CMeRo.cfunc
    def foo(self, x=None):
        print("B", x)

@CMeRo.cclass
class C(B):
    @CMeRo.ccall
    def foo(self, x=True, k:CMeRo.int = 3):
        print("C", x, k)
