from CMeRo.cimports.cpython import array
import array

a = CMeRo.declare(array.array, array.array('i', [1, 2, 3]))
ca = CMeRo.declare(CMeRo.int[:], a)

@CMeRo.cfunc
def overhead(a: CMeRo.object) -> CMeRo.int:
    ca: CMeRo.int[:] = a
    return ca[0]

@CMeRo.cfunc
def no_overhead(ca: CMeRo.int[:]) -> CMeRo.int:
    return ca[0]

print(overhead(a))  # new memory view will be constructed, overhead
print(no_overhead(ca))  # ca is already a memory view, so no overhead
