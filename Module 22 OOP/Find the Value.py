# Dictionary storing the given key-value pairs
d = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}

# Accept the key from the user and convert it to an integer
key = int(input("Enter a key (1 to 6): "))

# Check if the key exists in the dictionary and display its value
if key in d:
    print(f"The value for key {key} is: {d[key]}")
else:
    print("Key not found in the dictionary.")
