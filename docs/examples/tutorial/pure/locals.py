import CMeRo

@CMeRo.locals(a=CMeRo.long, b=CMeRo.long, n=CMeRo.longlong)
def foo(a, b, x, y):
    n = a * b
    # ...
