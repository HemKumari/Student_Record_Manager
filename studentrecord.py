stud = []

def add_stud():
    roll = int(input("Enter Roll No of Student: "))

    i = 0
    while i < len(stud):
        if stud[i]["roll"] == roll:
            print("Roll number exists.")
            return
        i += 1

    name = input("Enter Name Of Student: ")
    age = int(input("Enter age of Student: "))
    course = input("Enter Course in which Student is enrolled: ")
    marks = float(input("Enter marks obtained: "))
    standard = int(input("Enter Class of Student: "))

    new_stud = {
        "roll": roll,
        "name": name,
        "age": age,
        "marks": marks,
        "course": course,
        "standard": standard
    }

    stud.append(new_stud)
    print("Student Information added.")


def view_stud():
    if len(stud) == 0:
        print("No Student.")
        return

    print("\n--- All Students ---")
    i = 0
    while i < len(stud):
        s = stud[i]
        print("Roll:", s["roll"], "| Name:", s["name"], "| Age:", s["age"], "| Marks:", s["marks"], "| Course:", s["course"], "| Class:", s["standard"])
        i += 1


def search_stud():
    roll = int(input("Enter Roll No to search Student Record: "))
    i = 0
    while i < len(stud):
        if stud[i]["roll"] == roll:
            s = stud[i]
            print("\nStudent Found:")
            print("Roll :", s["roll"])
            print("Name :", s["name"])
            print("Age:", s["age"])
            print("Marks:", s["marks"])
            print("Course :", s["course"])
            print("Class :", s["standard"])
            return
        i += 1

    print("Student not found.")


def update_stud():
    roll = int(input("Enter Roll No to update: "))
    i = 0
    while i < len(stud):
        if stud[i]["roll"] == roll:
            print("Student found, enter new values (leave blank to keep old):")
            s = stud[i]

            new_name = input("New Name: ")
            if new_name != "":
                s["name"] = new_name

            new_age = int(input("New Age: "))
            if new_age != "":
                s["age"] = new_age

            new_marks = float(input("New Marks: "))
            if new_marks != "":
                s["marks"] = new_marks
                
            new_course = input("New Course: ")
            if new_course != "":
                s["course"] = new_course

            new_standard = input("New Class: ")
            if new_standard != "":
                s["standard"] = int(new_standard)

            print("Student updated.")
            return
        i += 1

    print("Student not found.")


def delete_stud():
    roll = int(input("Enter Roll No to delete: "))
    i = 0
    while i < len(stud):
        if stud[i]["roll"] == roll:
            stud.pop(i)
            print("Student Deleted.")
            return
        i += 1

    print("Student not found.")


while True:
    print("\n--- Student Manager ---")
    print("1. Add Student")
    print("2. View all Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter choice (1-6): ")

    if choice == "1":
        add_stud()
    elif choice == "2":
        view_stud()
    elif choice == "3":
        search_stud()
    elif choice == "4":
        update_stud()
    elif choice == "5":
        delete_stud()
    elif choice == "6":
        print("Goodbye, Thank You!")
        break
    else:
        print("Wrong Choice, Choose Again.")
