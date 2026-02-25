import functools
import CMeRo

@functools.total_ordering
@CMeRo.cclass
class ExtGe:
    x: CMeRo.int

    def __ge__(self, other):
        if not isinstance(other, ExtGe):
            return NotImplemented
        return self.x >= CMeRo.cast(ExtGe, other).x

    def __eq__(self, other):
        return isinstance(other, ExtGe) and self.x == CMeRo.cast(ExtGe, other).x
