# tag: openmp

from CMeRo.parallel import parallel
from CMeRo.cimports.openmp import omp_get_thread_num
import CMeRo

@CMeRo.cfunc
@CMeRo.nogil
def long_running_task1() -> CMeRo.void:
    pass

@CMeRo.cfunc
@CMeRo.nogil
def long_running_task2() -> CMeRo.void:
    pass

def do_two_tasks():
    thread_num: CMeRo.int
    with CMeRo.nogil, parallel(num_threads=2):
        thread_num = omp_get_thread_num()
        if thread_num == 0:
            long_running_task1()
        elif thread_num == 1:
            long_running_task2()
