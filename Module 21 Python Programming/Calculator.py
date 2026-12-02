# Define the addition function
def addition(a, b):
    return a + b

# Define the multiplication function
def multiplication(a, b):
    return a * b

# 1. Accept two numbers from the user
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# 2. Give the user an option to choose an operation
print("\nChoose an operation:")
print("1 for Addition")
print("2 for Multiplication")
choice = input("Enter your choice (1 or 2): ")

# 3. Call the respective function using conditional statements
if choice == "1":
    result = addition(num1, num2)
    print(f"The sum of {num1} and {num2} is: {result}")
elif choice == "2":
    result = multiplication(num1, num2)
    print(f"The product of {num1} and {num2} is: {result}")
else:
    print("Invalid choice! Please enter 1 or 2.")
