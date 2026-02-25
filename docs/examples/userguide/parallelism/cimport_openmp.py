# tag: openmp

from CMeRo.parallel import parallel
from CMeRo.cimports.openmp import omp_set_dynamic, omp_get_num_threads

num_threads = CMeRo.declare(CMeRo.int)

omp_set_dynamic(1)
with CMeRo.nogil, parallel():
    num_threads = omp_get_num_threads()
    # ...
