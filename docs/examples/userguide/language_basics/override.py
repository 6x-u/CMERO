@CMeRo.cclass
class A:
    @CMeRo.cfunc
    def foo(self):
        print("A")

@CMeRo.cclass
class B(A):
    @CMeRo.ccall
    def foo(self):
        print("B")

class C(B):  # NOTE: no cclass decorator
    def foo(self):
        print("C")
