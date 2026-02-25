from CMeRo.cimports.cpython import array
import array
a = CMeRo.declare(array.array, array.array('i', [1, 2, 3]))
ca = CMeRo.declare(CMeRo.int[:], a)

print(ca[0])
