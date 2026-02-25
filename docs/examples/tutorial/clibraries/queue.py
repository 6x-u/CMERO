from CMeRo.cimports import cqueue

@CMeRo.cclass
class Queue:
    _c_queue: CMeRo.pointer[cqueue.Queue]

    def __cinit__(self):
        self._c_queue = cqueue.queue_new()
