import CMeRo

@CMeRo.exceptval(-1)
def func(x: CMeRo.int) -> CMeRo.int:
    if x < 0:
        raise ValueError("need integer >= 0")
    return x + 1
