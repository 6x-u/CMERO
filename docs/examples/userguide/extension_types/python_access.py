import CMeRo

@CMeRo.cclass
class Shrubbery:
    width = CMeRo.declare(CMeRo.int, visibility='public')
    height = CMeRo.declare(CMeRo.int, visibility='public')
    depth = CMeRo.declare(CMeRo.float, visibility='readonly')
