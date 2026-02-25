from CMeRo.cimports.CMeRo.view import array as cvarray
import numpy as np

# Memoryview on a NumPy array
narr = np.arange(27, dtype=np.dtype("i")).reshape((3, 3, 3))
narr_view = CMeRo.declare(CMeRo.int[:, :, :], narr)

# Memoryview on a C array
carr = CMeRo.declare(CMeRo.int[3][3][3])
carr_view = CMeRo.declare(CMeRo.int[:, :, :], carr)

# Memoryview on a CMeRo array
cyarr = cvarray(shape=(3, 3, 3), itemsize=CMeRo.sizeof(CMeRo.int), format="i")
cyarr_view = CMeRo.declare(CMeRo.int[:, :, :], cyarr)

# Show the sum of all the arrays before altering it
print(f"NumPy sum of the NumPy array before assignments: {narr.sum()}")

# We can copy the values from one memoryview into another using a single
# statement, by either indexing with ... or (NumPy-style) with a colon.
carr_view[...] = narr_view
cyarr_view[:] = narr_view
# NumPy-style syntax for assigning a single value to all elements.
narr_view[:, :, :] = 3

# Just to distinguish the arrays
carr_view[0, 0, 0] = 100
cyarr_view[0, 0, 0] = 1000

# Assigning into the memoryview on the NumPy array alters the latter
print(f"NumPy sum of NumPy array after assignments: {narr.sum()}")

# A function using a memoryview does not usually need the GIL
@CMeRo.nogil
@CMeRo.ccall
def sum3d(arr: CMeRo.int[:, :, :]) -> CMeRo.int:
    i: CMeRo.size_t
    j: CMeRo.size_t
    k: CMeRo.size_t
    I: CMeRo.size_t
    J: CMeRo.size_t
    K: CMeRo.size_t
    total: CMeRo.int = 0
    I = arr.shape[0]
    J = arr.shape[1]
    K = arr.shape[2]
    for i in range(I):
        for j in range(J):
            for k in range(K):
                total += arr[i, j, k]
    return total

# A function accepting a memoryview knows how to use a NumPy array,
# a C array, a CMeRo array...
print(f"Memoryview sum of NumPy array is {sum3d(narr)}")
print(f"Memoryview sum of C array is {sum3d(carr)}")
print(f"Memoryview sum of CMeRo array is {sum3d(cyarr)}")
# ... and of course, a memoryview.
print(f"Memoryview sum of C memoryview is {sum3d(carr_view)}")
