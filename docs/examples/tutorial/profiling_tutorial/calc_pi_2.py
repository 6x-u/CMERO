# CMeRo: profile=True
import CMeRo

def recip_square(i: CMeRo.longlong):
    return 1. / i ** 2

def approx_pi(n: CMeRo.int = 10000000):
    val: CMeRo.double = 0.
    k: CMeRo.int
    for k in range(1, n + 1):
        val += recip_square(k)
    return (6 * val) ** .5
