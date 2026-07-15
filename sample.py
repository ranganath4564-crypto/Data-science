file = open("Student.txt", "w")
file.write("Hello World")
file.write("MCA Students")
file.close()
print("Data written successfully!")

# Read file
file = open("Student.txt", "r")
data = file.read()
print(data)
file.close()

# Read file line by line
file = open("Student.txt", "r")
for line in file:
    print(line)
file.close()

# Append data
file = open("Student.txt", "a")
file.write("\nPython Course")
file.close()
print("Data appended successfully!")

# Delete file and check existence
import os
if os.path.exists("Student.txt"):
    os.remove("Student.txt")
    print("File deleted")
else:
    print("File does not exist")

    
