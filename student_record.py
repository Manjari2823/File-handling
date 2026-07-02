# Mini Project - Student Record Management

print("------ STUDENT RECORD MANAGEMENT ------")

filename = "students.txt"

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter Name: ")
        roll = input("Enter Roll Number: ")
        dept = input("Enter Department: ")

        with open(filename, "a") as file:
            file.write(f"Name: {name}, Roll No: {roll}, Department: {dept}\n")

        print("Student record added successfully.")

    elif choice == "2":
        try:
            with open(filename, "r") as file:
                print("\nStudent Records")
                print("----------------------------")
                print(file.read())

        except FileNotFoundError:
            print("No student records found.")

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice. Please try again.")