import math
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass
    @abstractmethod

    def calculate_perimeter(self):
        pass

    def info(self):
        return "Фигура"

    def __eq__(self, other):
        if not isinstance(other, Shape):
            return NotImplemented
        return self.calculate_area() == other.calculate_area()

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def calculate_area(self):
        return self.side ** 2

    def calculate_perimeter(self):
        return 4 * self.side

    def info(self):
        return "Квадрат"

    def __str__(self):
        return f"Квадрат со стороной {self.side}"

    def __len__(self):
        return int(self.calculate_perimeter())

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        return math.pi * (self.radius ** 2)

    def calculate_perimeter(self):
        return 2 * math.pi * (self.radius ** 2)

    def info(self):
        return "Круг"

    def __str__(self):
        return f"Круг радиуса {self.radius} см"

    def __len__(self):
        return int(self.calculate_perimeter())

class GeometryCalculator:
    @staticmethod
    def validate_positive(number):
        if number < 0:
            raise ValueError("Число должно быть положительным")

    @staticmethod
    def calculate_diagonal(length, width):
        GeometryCalculator.validate_positive(length)
        GeometryCalculator.validate_positive(width)
        return math.sqrt(length ** 2 + width ** 2)

    @staticmethod
    def is_larger(shape1, shape2):
        area1 = shape1.calculate_area()
        area2 = shape2.calculate_area()
        if area1 > area2:
            return shape1
        elif area1 < area2:
            return shape2
        else:
            return None

if __name__ == "__main__":
    square1 = Square(5)
    square2 = Square(10)
    circle1 = Circle(4)

    # info()
    print(square1.info())
    print(circle1.info())

    # __str__
    print(square1)
    print(circle1)

    # площадь и периметр
    print("Площадь квадрата:", square1.calculate_area())
    print("Периметр квадрата:", square1.calculate_perimeter())
    print("Площадь круга:", circle1.calculate_area())
    print("Периметр круга:", circle1.calculate_perimeter())

    # __len__
    print("len(square1)", len(square1))
    print("len(circle1)", len(circle1))

    # __eq__
    print("square1 == square2", square1 == square2)

    # GeometryCalculator
    diagonal = GeometryCalculator.calculate_diagonal(3, 4)
    print(diagonal)

    bigger = GeometryCalculator.is_larger(square1, square2)
    print("Большая фигура:", bigger.info(), "с площадью", bigger.calculate_area())