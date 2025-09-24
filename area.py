from abc import ABC, abstractmethod
import math

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self, width, height):
            self.width = width
            self.height = height

    def area(self):
            return self.width * self.height
    


class Circle(Shape):
    def __init__(self, radius):
            self.radius = radius

    def area(self):
            return math.pi * self.radius ** 2


class Elipse(Shape):
    def __init__(self, major_axis, minor_axis):
            self.major_axis = major_axis
            self.minor_axis = minor_axis  

    def area(self):
            return math.pi * self.major_axis * self.minor_axis


class Triangle(Shape):
    def __init__(self, base, height):
            self.base = base
            self.height = height  

    def area(self):
            return 0.5 * self.base * self.height

class trapizoid(Shape):
    def __init__(self, a, b, height):
            self.a = a
            self.b = b  
            self.height = height

    def area(self):
            return 0.5 * (self.a + self.b) * self.height
    
class AreaCalculator:
    def __init__(self, shapes):
        self.shapes = shapes

    def total_area(self):
        return sum(shape.area() for shape in self.shapes)
    


c1=Circle(5)
r1=Rectangle(4,5)
t1=Triangle(4,5)
e1=Elipse(4,5)
shapes=[c1,r1,t1,e1]
calculator=AreaCalculator(shapes)
print("Total Area:", calculator.total_area())