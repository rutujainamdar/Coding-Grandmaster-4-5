# Function to check if a number is a Disarium number
def is_disarium(num):
    # Convert the number to a string to access each digit and its position
    digits = str(num)
    total = 0

    # Loop through each digit with its 1-based position
    for position, digit in enumerate(digits, start=1):
        total += int(digit) ** position

    # Return True if the sum equals the original number, otherwise False
    return total == num

# Accept a number from the user
number = int(input("Enter a number: "))

# Call the function and display the result
if is_disarium(number):
    print(f"{number} is a Disarium number.")
else:
    print(f"{number} is not a Disarium number.")
