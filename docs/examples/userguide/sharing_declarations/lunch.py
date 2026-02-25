import CMeRo
from CMeRo.cimports.c_lunch import eject_tomato as c_eject_tomato

def eject_tomato(speed: CMeRo.float):
    c_eject_tomato(speed)
