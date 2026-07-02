# Program to append new information

print("------ APPEND FILE ------")

file = open("student.txt", "a")

phone = input("Enter Phone Number: ")
email = input("Enter Email ID: ")

file.write(f"Phone      : {phone}\n")
file.write(f"Email      : {email}\n")

file.close()

print("\nData appended successfully.")