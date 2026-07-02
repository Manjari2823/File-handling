# Program to read the complete file

print("------ READ FILE ------")

file = open("student.txt", "r")

content = file.read()

print("\nStudent Details\n")
print(content)

file.close()