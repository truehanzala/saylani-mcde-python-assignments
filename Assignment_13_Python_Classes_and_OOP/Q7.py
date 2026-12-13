"""Q7. Shape Calculator - Abstraction (Beginner)"""
from abc import ABC, abstractmethod

PI = 3.14159


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return PI * self.radius ** 2

    def perimeter(self):
        return 2 * PI * self.radius


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


if __name__ == "__main__":
    c = Circle(5)
    r = Rectangle(4, 6)
    print(f"Circle (r=5)      -> Area: {c.area():.4f}, Perimeter: {c.perimeter():.4f}")
    print(f"Rectangle (4 x 6) -> Area: {r.area()}, Perimeter: {r.perimeter()}")

    print("\nAttempting to instantiate Shape directly:")
    try:
        s = Shape()
    except TypeError as e:
        print("  TypeError:", e)
    print("  Explanation: Shape is an abstract base class with abstract methods, so")
    print("  Python refuses to create it. Only subclasses that implement every")
    print("  abstract method (area and perimeter) can be instantiated.")
