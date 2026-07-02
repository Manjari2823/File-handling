# Program to read the file line by line

print("------ READ LINE BY LINE ------")

file = open("student.txt", "r")

for line in file:
    print(line.strip())

file.close()

print("\nFile reading completed.")