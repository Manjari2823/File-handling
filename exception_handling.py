# Program to handle file exceptions

print("------ EXCEPTION HANDLING ------")

filename = input("Enter the file name to open: ")

try:
    file = open(filename, "r")
    print("\nFile Content:\n")
    print(file.read())
    file.close()

except FileNotFoundError:
    print("\nError: File not found.")

except Exception as e:
    print("\nAn error occurred:", e)