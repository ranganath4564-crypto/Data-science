a = 45
b = 50
c = a + b
print(c)

# string
a = "apple"
print(a)

# list
fruits = ["apple", "banana", "cherry", "date", "elderberry"]

print("Original list:", fruits)
print("First 3 items:", fruits[0:3])
print("Last 2 items:", fruits[-2:])
print("Every second item:", fruits[::2])
print("Items from index 1 to 3:", fruits[1:4])

# float
float_num = 3.14
print(float_num)

# double
double_num = 2.7182877777777777
print(double_num)

# Conditional statements

Age = int(input("Enter your age: "))

if Age > 18:
    print("You are eligible to vote.")
elif Age == 18:
    print("You are also eligible to vote.")
else:
    print("You are not eligible to vote.")

# Tuple program
numbers = (10, 20, 30, 40)
numbers = numbers + (50,)
numbers = numbers + (60, 70, 80)
print("Tuple:", numbers)
print("First item:", numbers[0])
print("Last item:", numbers[-1])

# Conditional statements example with tuple membership

flowers = ("rose", "tulip", "daisy", "sunflower", "lily")

choice = input("Enter a flower name: ").strip().lower()

if choice in flowers:
    print(f"{choice} is available.")
else:
    print(f"{choice} is not available.")

# Dictionary program
student_marks = {"Alice": 85, "Bob": 90, "Charlie": 78}
print("Student grades:", student_marks)

# Adding a new student grade
new_student = input("Enter new student name: ")
new_grade = int(input(f"Enter grade for {new_student}: "))
student_marks[new_student] = new_grade
print("Updated student grades:", student_marks)

# removing a student grade
remove_student = input("Enter student name to remove: ")
if remove_student in student_marks:
    del student_marks[remove_student]
    print("Updated student grades:", student_marks)
else:
    print("Student not found.")

    #update a student grade
    update_student = input("Enter student name to update: ")
    if update_student in student_marks:
        new_grade = int(input(f"Enter new grade for {update_student}: "))
        student_marks[update_student] = new_grade
        print("Updated student grades:", student_marks)
    else:
        print("Student not found.")

# Set program
unique_animals = {"cat", "dog", "rabbit", "parrot"}
print("Unique animals:", unique_animals)
