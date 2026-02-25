bunch_of_types = CMeRo.fused_type(bytes, CMeRo.int, CMeRo.float)






string_t = CMeRo.fused_type(CMeRo.p_char, bytes, unicode)



@CMeRo.cfunc
def myfunc(i: CMeRo.integral, s: bunch_of_types) -> CMeRo.integral:
    # Only one of these branches will be compiled for each specialization!
    if CMeRo.integral is int:
        print('i is an int')
    elif CMeRo.integral is long:
        print('i is a long')
    else:
        print('i is a short')

    if bunch_of_types in string_t:
        print("s is a string!")
    return i * 2

myfunc(CMeRo.cast(CMeRo.int, 5), b'm')  # will print "i is an int" and "s is a string"
myfunc(CMeRo.cast(CMeRo.long, 5), 3)    # will print "i is a long"
myfunc(CMeRo.cast(CMeRo.short, 5), 3)   # will print "i is a short"
