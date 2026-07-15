"""Write a class Mobile with attributes brand and price
Create two objects of the class and display their attributes using a method
"""

class Mobile:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def display_info(self):
        print(f"Brand: {self.brand}, Price: ${self.price}")


# Create two objects
mobile1 = Mobile("iPhone", 1000)
mobile2 = Mobile("Samsung", 800)
mobile3 = Mobile("OnePlus", 700)

# Display their info using method
print("Mobile 1:")
mobile1.display_info()

print("\nMobile 2:")
mobile2.display_info()

print("\nMobile 3:")
mobile3.display_info()

"""Define  a class Student with attributes name and marks
Write a method to display_info() that
prints the name and marks of the student
create multiple objects  of the student class and call the method on each"""""
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display_info(self):
        print(f"Name: {self.name}, Marks: {self.marks}")

# Create multiple objects of the Student class
student1 = Student("Anil", 85)
student2 = Student("Babu", 90)
student3 = Student("Charan", 78)
student4 = Student("Ram", 100)
student5 = Student("Ravi", 95)

# Call the method on each object
print("Student 1:")
student1.display_info()

print("\nStudent 2:")
student2.display_info()

print("\nStudent 3:")
student3.display_info()

print("\nStudent 4:")
student4.display_info()

print("\nStudent 5:")
student5.display_info()


"""Define a class Employee with attributes name and salary
Write a method to display_info() that prints the name and salary of the employee
"""

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_info(self):
        print(f"Name: {self.name}, Salary: ${self.salary}")

# Create multiple objects of the Employee class
employee1 = Employee("Anand", 50000)
employee2 = Employee("Bhargav", 60000)
employee3 = Employee("Pavan", 70000)

# Call the method on each object
print("Employee 1:")
employee1.display_info()

print("\nEmployee 2:")
employee2.display_info()

print("\nEmployee 3:")
employee3.display_info()

"""Define a class Book with attributes title, author, and price
Write a method to display_info() that prints the title, author, and price of the book
"""

class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def display_info(self):
        print(f"Title: {self.title}, Author: {self.author}, Price: ${self.price}")


# Create multiple objects of the Book class
book1 = Book("The Great Gatsby", "F. Scott Fitzgerald", 10.99)
book2 = Book("To Kill a Mockingbird", "Harper Lee", 12.99)
book3 = Book("1984", "George Orwell", 9.99)

# Call the method on each object
print("\nBook 1:")
book1.display_info()

print("\nBook 2:")
book2.display_info()

print("\nBook 3:")
book3.display_info()