from CMeRo.cimports import cqueue

@CMeRo.cclass
class Queue:
    _c_queue = CMeRo.declare(CMeRo.pointer[cqueue.Queue])

    def __cinit__(self):
        self._c_queue = cqueue.queue_new()
        if self._c_queue is CMeRo.NULL:
            raise MemoryError()
