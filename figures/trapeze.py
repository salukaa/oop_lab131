import math
from .figure import Figure


class Trapeze(Figure):

    def __init__(self, a, b, c, d):
        self.a = a
        self.b = b
        self.c = c
        self.d = d

    def perimeter(self):
        return self.a + self.b + self.c + self.d

    def area(self):
        try:
            h = math.sqrt(self.c**2 - ((self.b - self.a)/2)**2)
            return (self.a + self.b) / 2 * h
        except:
            return 0

    def name(self):
        return "Trapeze"