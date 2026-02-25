from CMeRo.parallel import prange

i = CMeRo.declare(CMeRo.int)
n = CMeRo.declare(CMeRo.int, 30)
sum = CMeRo.declare(CMeRo.int, 0)

for i in prange(n, nogil=True):
    sum += i

print(sum)
