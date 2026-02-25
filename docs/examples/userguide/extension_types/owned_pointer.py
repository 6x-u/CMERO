import CMeRo
from CMeRo.cimports.libc.stdlib import free

@CMeRo.cclass
class OwnedPointer:
    ptr: CMeRo.p_void

    def __dealloc__(self):
        if self.ptr is not CMeRo.NULL:
            free(self.ptr)

    @staticmethod
    @CMeRo.cfunc
    def create(ptr: CMeRo.p_void):
        p = OwnedPointer()
        p.ptr = ptr
        return p
