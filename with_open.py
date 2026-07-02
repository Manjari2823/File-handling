# Program to read a file using with open()

print("------ USING WITH OPEN ------")

try:
    with open("student.txt", "r") as file:
        content = file.read()
        print("\nStudent Details\n")
        print(content)

    print("\nFile closed automatically.")

except FileNotFoundError:
    print("File does not exist.")