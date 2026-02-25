from CMeRo.cimports.cpython.mem import PyMem_Malloc, PyMem_Realloc, PyMem_Free

@CMeRo.cclass
class SomeMemory:
    data: CMeRo.p_double

    def __cinit__(self, number: CMeRo.size_t):
        # allocate some memory (uninitialised, may contain arbitrary data)
        self.data = CMeRo.cast(CMeRo.p_double, PyMem_Malloc(
            number * CMeRo.sizeof(CMeRo.double)))
        if not self.data:
            raise MemoryError()

    def resize(self, new_number: CMeRo.size_t):
        # Allocates new_number * sizeof(double) bytes,
        # preserving the current content and making a best-effort to
        # reuse the original data location.
        mem = CMeRo.cast(CMeRo.p_double, PyMem_Realloc(
            self.data, new_number * CMeRo.sizeof(CMeRo.double)))
        if not mem:
            raise MemoryError()
        # Only overwrite the pointer if the memory was really reallocated.
        # On error (mem is NULL), the originally memory has not been freed.
        self.data = mem

    def __dealloc__(self):
        PyMem_Free(self.data)  # no-op if self.data is NULL
