char_or_float = CMeRo.fused_type(CMeRo.char, CMeRo.double)



@CMeRo.ccall
def plus_one(var: char_or_float) -> char_or_float:
    return var + 1


def show_me():

    a: CMeRo.char = 127
    b: CMeRo.double = 127
    print('char', plus_one(a))
    print('float', plus_one(b))
