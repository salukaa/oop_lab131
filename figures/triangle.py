import math
from .figure import Figure

class Triangle(Figure):

    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def perimeter(self):
        return self.a + self.b + self.c

    def area(self):
        p = self.perimeter() / 2
        if p <= self.a or p <= self.b or p <= self.c:
            return 0
        return math.sqrt(p * (p-self.a) * (p-self.b) * (p-self.c))

    def name(self):
        return "Triangle"