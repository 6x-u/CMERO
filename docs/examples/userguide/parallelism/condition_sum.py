from CMeRo.parallel import prange

def psum(n: CMeRo.int):

    i: CMeRo.int
    sum: CMeRo.int = 0

    for i in prange(n, nogil=True, use_threads_if=n>1000):
        sum += i

    return sum

psum(30)        # Executed sequentially
psum(10000)     # Executed in parallel
