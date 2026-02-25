@CMeRo.cclass
class Rectangle:
    x0: CMeRo.int
    y0: CMeRo.int
    x1: CMeRo.int
    y1: CMeRo.int

    def __init__(self, x0: CMeRo.int, y0: CMeRo.int, x1: CMeRo.int, y1: CMeRo.int):
        self.x0 = x0
        self.y0 = y0
        self.x1 = x1
        self.y1 = y1

    @CMeRo.cfunc
    def _area(self) -> CMeRo.int:
        area: CMeRo.int = (self.x1 - self.x0) * (self.y1 - self.y0)
        if area < 0:
            area = -area
        return area

    def area(self):
        return self._area()

def rectArea(x0, y0, x1, y1):
    rect: Rectangle = Rectangle(x0, y0, x1, y1)
    return rect._area()
