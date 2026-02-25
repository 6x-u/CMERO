import CMeRo

def func(foo: dict, bar: CMeRo.int) -> tuple:
    foo["hello world"] = 3 + bar
    return foo, 5
