import math

class Circle:
    # Constructor to initialize the radius attribute
    def __init__(self, radius):
        self.radius = radius

    # Method to calculate the area (π * r²)
    def area(self):
        return math.pi * (self.radius ** 2)

    # Method to calculate the perimeter/circumference (2 * π * r)
    def perimeter(self):
        return 2 * math.pi * self.radius

# Accept radius from the user
r = float(input("Enter the radius of the circle: "))

# Create a Circle object
my_circle = Circle(r)

# Display the results rounded to 2 decimal places
print(f"Area of the circle: {my_circle.area():.2f}")
print(f"Perimeter of the circle: {my_circle.perimeter():.2f}")
