import numpy as np
import CMeRo

myarray: CMeRo.int[:, ::1] = np.arange(20, dtype=np.intc).reshape((2, 10))

my_fused_type = CMeRo.fused_type(CMeRo.int[:, ::1], CMeRo.float[:, ::1])



def func(array: my_fused_type):
    print("func called:", CMeRo.typeof(array))

func["int[:, ::1]"](myarray)
