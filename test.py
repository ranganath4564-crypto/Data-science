def sum_numbers(a, b):
    print(a + b)


sum_numbers(10, 50)
sum_numbers(55, 99)

square = lambda x: x * x
print("Square of 95:", square(95))

print("\nNumbers from 1 to 10:")
for i in range(1, 11):
    print(i)

print("\nWhile loop from 0 to 9:")
i = 0
while i < 10:
    print(i)
    i += 1

print("\nBreak example:")
for j in range(1, 100):
    if j == 50:
        break
    print(j)

print("\nContinue example:")
for k in range(1, 100):
    if k == 50:
        continue
    print(k)

name = input("Enter your name: ")
age = int(input("Enter your age: "))
print(f"{name} is {age} years old.")

name="ram"
print(len(name))

#type casting

print("\nType casting:")
int_num = int(input("Enter an integer: "))
float_num = float(input("Enter a float: "))
print(f"Integer: {int_num}, Float: {float_num}")

int_str = str(int_num)
print(f"Integer as string: {int_str}")

float_str = str(float_num)
print(f"Float as string: {float_str}")

print("\nList methods:")
my_list = [1, 2, 2, 3, 4, 5]
print("Original list:", my_list)
#append
my_list.append(6)
print("After append:", my_list)
#remove
my_list.remove(2)
print("After remove:", my_list)
#insert
my_list.insert(2, 10)
print("After insert:", my_list)
#sort
my_list.sort()
print("After sort:", my_list)
#reverse
my_list.reverse()
print("After reverse:", my_list)
#pop
my_list.pop()
print("After pop:", my_list)
print("Index of 4:", my_list.index(4))
print("Count of 2:", my_list.count(2))


#try and catch block
try:
    num1 = int(input("Enter a number: "))
    num2 = int(input("Enter another number: "))
    result = num1 / num2
    print(f"Result: {result}")
except ValueError:
    print("Please enter valid integers.")
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")