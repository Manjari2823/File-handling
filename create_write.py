# Program to create a file and write data into it

print("------ CREATE AND WRITE FILE ------")

file = open("student.txt", "w")

name = input("Enter Student Name: ")
roll_no = input("Enter Roll Number: ")
department = input("Enter Department: ")
college = input("Enter College Name: ")

file.write("STUDENT DETAILS\n")
file.write("====================\n")
file.write(f"Name       : {name}\n")
file.write(f"Roll No    : {roll_no}\n")
file.write(f"Department : {department}\n")
file.write(f"College    : {college}\n")

file.close()

print("\nStudent details saved successfully.")