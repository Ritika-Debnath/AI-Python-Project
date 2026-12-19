student = {}

while True:
    print("\n------STUDENT MANAGER APP------")
    print("1. Add Student")
    print("2. View Students")
    print("3. Check Result")
    print("4. Exit")

    choise = input("Enter your choise : ")

# 1. Add student:-
    if choise == "1":
        name = input("Enter Student Name: ")
        marks = int(input("Enter Marks: "))
        student[name] = marks           # This will add the student name and marks in the dictionary
        print(f"{name} SUCCESSFULLY ADDED!")

# 2. View Students :- 
    elif choise == "2":
        if not student:
            print("No student found!")
        else:
            for name, marks in student.items():     # This for loop will iterate through the dictionary and print the name and marks of each student
                print(name, ":", marks)

# 3. Check results
    elif choise == "3":
        name = input("Enter Student Name: ")
        if name in student:
            marks = student[name]

            if marks >= 40:
                print("PASS")
            else:
                print("FAIL")
        else:
            print("Student not found!")

# 4. Exit:-
    elif choise == "4":
        print("Exiting....")
        break

    else:
        print("In-valid input!")       