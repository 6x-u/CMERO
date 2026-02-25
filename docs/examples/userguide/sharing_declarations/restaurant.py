import CMeRo
from CMeRo.cimports.dishes import spamdish, sausage

@CMeRo.cfunc
def prepare(d: CMeRo.pointer[spamdish]) -> CMeRo.void:
    d.oz_of_spam = 42
    d.filler = sausage

def serve():
    d: spamdish
    prepare(CMeRo.address(d))
    print(f'{d.oz_of_spam} oz spam, filler no. {d.filler}')
