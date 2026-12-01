# Student Management System
# By using tuples , sets , and dictionaries, we can create a simple student
# management system that allows us to store and manage student information efficiently.
# Below is an example implementation of such a system:

print("================================")
print("   Student Management System    ")
print("================================")
# List to store student information
students = []
# Set to store unique student IDs
courses = set()
# Tuple for system info _ fixed data
system_info = ("Student Management System", "Version 1.0", "Developed by Mariam")
print("Welcome to ", system_info[0])
print("Version: ", system_info[1])
print("Developed by: ", system_info[2])
print("================================\n")

# Add Student Function
def add_student():
    print("\n----Add New Student----")
    name = input("Enter student name: ")
    roll_number = input("Enter roll number: ")
    age = int (input("Enter age: "))
    course = input("Enter course: ")
    percentage = float(input("Enter percentage: "))
# Create a student dictionary to store student information
    student = {
        "name": name,
        "roll_number": roll_number,
        "age": age,
        "course": course,
        "percentage":percentage
 }    

# Add the student to the list and course to the set
    students.append(student)

# Addcourse to the set (auto removes duplicates)
    courses.add(course)

print("\n Student added successfully!")
print("Total Students: ", str(len(students)))
# Search Student Function
def search_student():
    print("\n----Search Student----")
    search_name = input("Enter student name to search: ")
    found = False

    for student in students:
        if student["name"].lower() == search_name.lower():
            print("\nStudent Found!")
            print("----------------------------")
            print("Name   :"+ student["name"])
            print("Roll No:"+ student["roll_number"])
            print("Age    :"+ str(student["age"]))
            print("Course :"+ student["course"])
            print("Percentage :"+ str(student["percentage"])+'%')
            print("----------------------------")
            found = True
            break
    if not found:
            print("\nStudent not found!")
# Display All Students Function
def display_all_students():
    print("\n----All Students----")
    if  len(students) == 0:
        print("No students added yet!")
        return
    print("Total Students: " + str(len(students)))
    print("----------------------------")
    for i, student in enumerate(students):
        print(f"\nStudent {i+1}:")
        print("Name   :"+ student["name"])
        print("Roll No:"+ student["roll_number"])
        print("Age    :"+ str(student["age"]))
        print("Course :"+ student["course"])
        print("Percentage :"+ str(student["percentage"])+'%')
        print("----------------------------")
# Display All Courses Function
def show_courses():
    print("\n----Available Courses----")
    if len(courses) == 0:
        print("No courses available yet!")
        return
    print("Total Unique Courses:" + str(len(courses)))
    for course in courses:
        print("->" + course)
# Main Menu
def main_menu():
    while True:
        print("\n================================")
        print("_------------Main Menu------------_")
        print("================================")
        print("\n----Main Menu----")
        print("1. Add Student")
        print("2. Search Student")
        print("3. Display All Students")
        print("4. Show Available Courses")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_student()
        elif choice == "2":
            search_student()
        elif choice == "3":
            display_all_students()
        elif choice == "4":
            show_courses()
        elif choice == "5":
            print("Exiting the system. Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")
main_menu()