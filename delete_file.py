# Program to delete a file

import os

print("------ DELETE FILE ------")

filename = input("Enter the file name to delete: ")

if os.path.exists(filename):
    os.remove(filename)
    print("File deleted successfully.")
else:
    print("File does not exist.")