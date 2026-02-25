import CMeRo

def func():
    # CMeRo types are evaluated as for cdef declarations
    x: CMeRo.int               # cdef int x
    y: CMeRo.double = 0.57721  # cdef double y = 0.57721
    z: CMeRo.float = 0.57721   # cdef float z  = 0.57721

    # Python types shadow CMeRo types for compatibility reasons
    a: float = 0.54321          # cdef double a = 0.54321
    b: int = 5                  # cdef object b = 5
    c: long = 6                 # cdef object c = 6
    pass

@CMeRo.cclass
class A:
    a: CMeRo.int
    b: CMeRo.int

    def __init__(self, b=0):
        self.a = 3
        self.b = b
