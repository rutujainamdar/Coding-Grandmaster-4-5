# Define a blueprint (Class) for a Car
class Car:
    def __init__(self, brand, color):
        # Attributes
        self.brand = brand
        self.color = color

    # Behavior
    def drive(self):
        print(f"The {self.color} {self.brand} is driving.")

# Create two separate, independent objects
car1 = Car("Toyota", "Red")
car2 = Car("Honda", "Blue")

car1.drive()  # Output: The Red Toyota is driving.
car2.drive()  # Output: The Blue Honda is driving.
