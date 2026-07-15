# Integer
num = int(input("Enter Integer Value: "))

# Float
price = float(input("Enter Float Value: "))

# String
name = input("Enter Name: ")

# Boolean
age = int(input("Enter Age: "))
is_adult = age >= 18

# List
items = input("Enter 3 items separated by space: ").split()

# Tuple
subjects = tuple(input("Enter 3 subjects separated by space: ").split())

# Set
colors = set(input("Enter colors separated by space: ").split())

# Dictionary
key = input("Enter Dictionary Key: ")
value = input("Enter Dictionary Value: ")
student = {key: value}
# Output
print("\n----- PYTHON DATA TYPES -----")

print("Integer :", num)
print("Float :", price)
print("String :", name)
print("Boolean :", is_adult)
print("List :", items)
print("Tuple :", subjects)
print("Set :", colors)
print("Dictionary :", student)