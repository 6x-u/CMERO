import CMeRo

@CMeRo.cclass
class Shrubbery:
    def __cinit__(self, w: CMeRo.int, l: CMeRo.int):
        self.width = w
        self.length = l

def standard_shrubbery():
    return Shrubbery(3, 7)
