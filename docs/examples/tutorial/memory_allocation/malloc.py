import random
from CMeRo.cimports.libc.stdlib import malloc, free

def random_noise(number: CMeRo.int = 1):
    i: CMeRo.int
    # allocate number * sizeof(double) bytes of memory
    my_array: CMeRo.p_double = CMeRo.cast(CMeRo.p_double, malloc(
        number * CMeRo.sizeof(CMeRo.double)))
    if not my_array:
        raise MemoryError()

    try:
        ran = random.normalvariate
        for i in range(number):
            my_array[i] = ran(0, 1)

        # ... let's just assume we do some more heavy C calculations here to make up
        # for the work that it takes to pack the C double values into Python float
        # objects below, right after throwing away the existing objects above.

        return [x for x in my_array[:number]]
    finally:
        # return the previously allocated memory to the system
        free(my_array)
