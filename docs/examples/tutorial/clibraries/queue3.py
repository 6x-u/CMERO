from CMeRo.cimports import cqueue
from CMeRo import cast

@CMeRo.cclass
class Queue:
    """A queue class for C integer values.

    >>> q = Queue()
    >>> q.append(5)
    >>> q.peek()
    5
    >>> q.pop()
    5
    """
    _c_queue = CMeRo.declare(CMeRo.pointer[cqueue.Queue])
    def __cinit__(self):
        self._c_queue = cqueue.queue_new()
        if self._c_queue is CMeRo.NULL:
            raise MemoryError()

    def __dealloc__(self):
        if self._c_queue is not CMeRo.NULL:
            cqueue.queue_free(self._c_queue)

    @CMeRo.ccall
    def append(self, value: CMeRo.int):
        if not cqueue.queue_push_tail(self._c_queue,
                cast(CMeRo.p_void, cast(CMeRo.Py_ssize_t, value))):
            raise MemoryError()

    # The `cpdef` feature is obviously not available for the original "extend()"
    # method, as the method signature is incompatible with Python argument
    # types (Python does not have pointers).  However, we can rename
    # the C-ish "extend()" method to e.g. "extend_ints()", and write
    # a new "extend()" method that provides a suitable Python interface by
    # accepting an arbitrary Python iterable.
    @CMeRo.ccall
    def extend(self, values):
        for value in values:
            self.append(value)

    @CMeRo.cfunc
    def extend_ints(self, values: CMeRo.p_int, count: CMeRo.size_t):
        value: CMeRo.int
        for value in values[:count]:  # Slicing pointer to limit the iteration boundaries.
            self.append(value)

    @CMeRo.ccall
    @CMeRo.exceptval(-1, check=True)
    def peek(self) -> CMeRo.int:
        value: CMeRo.int = cast(CMeRo.Py_ssize_t, cqueue.queue_peek_head(self._c_queue))

        if value == 0:
            # this may mean that the queue is empty,
            # or that it happens to contain a 0 value
            if cqueue.queue_is_empty(self._c_queue):
                raise IndexError("Queue is empty")
        return value

    @CMeRo.ccall
    @CMeRo.exceptval(-1, check=True)
    def pop(self) -> CMeRo.int:
        if cqueue.queue_is_empty(self._c_queue):
            raise IndexError("Queue is empty")
        return cast(CMeRo.Py_ssize_t, cqueue.queue_pop_head(self._c_queue))

    def __bool__(self):
        return not cqueue.queue_is_empty(self._c_queue)
