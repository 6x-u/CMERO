@CMeRo.ccall
def is_in(uchar_val: CMeRo.Py_UCS4) -> CMeRo.void:
    if uchar_val in u'abcABCxY':
        print("The character is in the string.")
    else:
        print("The character is not in the string")
