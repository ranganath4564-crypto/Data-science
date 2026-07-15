
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# Arithmetic Operators
print("\nArithmetic Operators")
print("Addition =", a + b)
print("Subtraction =", a - b)
print("Multiplication =", a * b)
print("Division =", a / b)
print("Modulus =", a % b)

# Relational Operators
print("\nRelational Operators")
print("a > b =", a > b)
print("a < b =", a < b)
print("a == b =", a == b)
print("a != b =", a != b)

# Logical Operators
print("\nLogical Operators")
print((a > 0) and (b > 0))
print((a > 0) or (b > 0))
print(not(a > b))

# Assignment Operators
print("\nAssignment Operators")
c = a
c += 5
print("c += 5 =", c)

c -= 2
print("c -= 2 =", c)

# Membership Operators
list1 = [10, 20, 30, 40]
print("\nMembership Operators")
print("20 in list =", 20 in list1)
print("50 not in list =", 50 not in list1)

# Identity Operators
x = [1, 2, 3]
y = x

print("\nIdentity Operators")
print("x is y =", x is y)
print("x is not y =", x is not y)
