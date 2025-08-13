from abc import ABC, abstractmethod

PI = 3.141592653589793

def is_close(a, b, tol=1e-9):
    return abs(a - b) < tol

# Abstract Base Class
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
    
    @abstractmethod
    def perimeter(self):
        pass

    @abstractmethod
    def __str__(self):
        pass

    @abstractmethod
    def __repr__(self):
        pass

    @abstractmethod
    def __eq__(self, other):
        pass

    @abstractmethod
    def __call__(self):
        pass

# Circle subclass
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return PI * self.radius ** 2
    
    def perimeter(self):
        return 2 * PI * self.radius
    
    def __str__(self):
        return f"Circle with radius {self.radius:.2f}"
    
    def __repr__(self):
        return f"Circle(radius={self.radius})"
    
    def __eq__(self, other):
        if not isinstance(other, Shape):
            return NotImplemented
        return is_close(self.area(), other.area())
    
    def __call__(self):
        return ("Circle", self.area())

# Rectangle subclass
class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width
    
    def area(self):
        return self.length * self.width
    
    def perimeter(self):
        return 2 * (self.length + self.width)
    
    def __str__(self):
        return f"Rectangle with length {self.length:.2f} and width {self.width:.2f}"
    
    def __repr__(self):
        return f"Rectangle(length={self.length}, width={self.width})"
    
    def __eq__(self, other):
        if not isinstance(other, Shape):
            return NotImplemented
        return is_close(self.area(), other.area())
    
    def __call__(self):
        return ("Rectangle", self.area())
c = Circle(5)
r = Rectangle(4, 3)
print("Area of Circle:", c.area())  # Output: 78.53981633974483
print("Area of Rectangle:", r.area())  # Output: 12
print("perimeter of Circle:", c.perimeter())  # Output: 31.41592653589793       
print("Perimeter of Rectangle:", r.perimeter())  # Output: 14