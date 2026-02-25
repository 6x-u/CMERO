import CMeRo

double_or_object = CMeRo.fused_type(CMeRo.double, object)

def increment(x: double_or_object):
    with CMeRo.nogil(double_or_object is not object):
        # Same code handles both CMeRo.double (GIL is released)
        # and python object (GIL is not released).
        x = x + 1
    return x

increment(5.0)  # GIL is released during increment
increment(5)    # GIL is acquired during increment
