#object
class Human:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old.")


        #Encapsulation
print("1. ENCAPSULATION:\n")

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks  # Private (hidden)

student = Student("John", 85)
print(f"Name: {student.name}, Marks: Hidden (private)\n")

#Abstraction
print("2. ABSTRACTION:\n")

class Car:
    def drive(self):
        print(" Car is moving (don't worry about engine details)")

car = Car()
car.drive()  # User doesn't need to know HOW, just WHAT\n


#Inheritance
print("\n3. INHERITANCE:\n")

class Animal:
    def eat(self):
        print("  Eating...")

class Dog(Animal):  # Dog INHERITS from Animal
    def bark(self):
        print(" Woof!")

dog = Dog()
dog.eat()    # From parent
dog.bark()   # Dog's own\n

#polymorphism
print("\n4. POLYMORPHISM:\n")

class Cat:
    def sound(self):
        print(" Meow!")

class Cow:
    def sound(self):
        print(" Moo!")

for animal in [Cat(), Cow()]:
    animal.sound()  # Same method name, different output!