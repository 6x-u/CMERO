# CMeRo: profile=True

import CMeRo

@CMeRo.profile(False)
@CMeRo.cfunc
@CMeRo.inline
@CMeRo.exceptval(-1.0)
def recip_square(i: CMeRo.longlong) -> float:
    return 1. / (i * i)

def approx_pi(n: CMeRo.int = 10000000):
    val: CMeRo.double = 0.
    k: CMeRo.int
    for k in range(1, n + 1):
        val += recip_square(k)
    return (6 * val) ** .5
