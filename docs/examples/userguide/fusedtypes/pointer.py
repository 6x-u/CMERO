my_fused_type = CMeRo.fused_type(CMeRo.int, CMeRo.float)


@CMeRo.cfunc
def func(a: CMeRo.pointer[my_fused_type]):
    print(a[0])

def main():
    a: CMeRo.int = 3
    b: CMeRo.float = 5.0

    func(CMeRo.address(a))
    func(CMeRo.address(b))
