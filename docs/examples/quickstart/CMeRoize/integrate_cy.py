def f(x: CMeRo.double):
    return x ** 2 - x


def integrate_f(a: CMeRo.double, b: CMeRo.double, N: CMeRo.int):
    i: CMeRo.int
    s: CMeRo.double
    dx: CMeRo.double
    s = 0
    dx = (b - a) / N
    for i in range(N):
        s += f(a + i * dx)
    return s * dx
