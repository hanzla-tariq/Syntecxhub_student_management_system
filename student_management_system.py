import csv
import os
# student class for student data
class Student:
    def __init__(self, id, name, grade):
        self.id = id
        self.name = name
        self.grade = grade
# manager class to manage functions to perform
class Manager:
    FILE_NAME = "student.csv"
    def __init__(self):
        # Create file with header if it doesn't exist
        if not os.path.exists(self.FILE_NAME):
            with open(self.FILE_NAME, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["ID", "Name", "Grade"])
    # to read all students
    def read_all_students(self):
        students = []
        with open(self.FILE_NAME, "r", newline="") as file:
            reader = csv.reader(file)
            next(reader)  # skip header
            for row in reader:
                if row:
                    students.append(Student(row[0], row[1], row[2]))
        return students
    # to write all students
    def write_all_students(self, students):
        with open(self.FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Name", "Grade"])
            for st in students:
                writer.writerow([st.id, st.name, st.grade])
    # to check if id is unique
    def is_unique_id(self, id):
        students = self.read_all_students()
        for st in students:
            if st.id == id:
                return False
        return True
    # to add a student
    def add_a_student(self, id, name, grade):
        if not self.is_unique_id(id):
            print("ID already exists!")
            return
        with open(self.FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([id, name, grade])
        print("Student added successfully!")
    # to view list of students
    def view_list(self):
        students = self.read_all_students()
        if not students:
            print("No records found.")
            return
        print("\n--- Student List ---")
        for st in students:
            print(f"ID: {st.id} | Name: {st.name} | Grade: {st.grade}")
    # to update student
    def update_student(self, id):
        students = self.read_all_students()
        found = False
        for st in students:
            if st.id == id:
                found = True
                st.name = input("Enter new name: ")
                st.grade = input("Enter new grade: ")
                break
        if not found:
            print("Student not found.")
        else:
            self.write_all_students(students)
            print("Student updated successfully!")
    # to delete student
    def delete_student(self, id):
        students = self.read_all_students()
        new_list = []
        found = False
        for st in students:
            if st.id == id:
                found = True
            else:
                new_list.append(st)
        if not found:
            print("Student not found.")
        else:
            self.write_all_students(new_list)
            print("Student deleted successfully!")
def main():
    manager = Manager()
    while True:
        print("\n--- Student Management System ---")
        print("1. Add a student")
        print("2. Update a student")
        print("3. Delete a student")
        print("4. View student list")
        print("5. Exit")
        try:
            choice = int(input("Enter your choice: "))
            if choice == 1:
                try:
                    id = int(input("Enter ID: "))
                except ValueError:
                    print("ID must be a number. Please enter a number")
                name = input("Enter name: ")
                grade = input("Enter grade: ")
                manager.add_a_student(id, name, grade)
            elif choice == 2:
                id = input("Enter ID to update: ")
                manager.update_student(id)
            elif choice == 3:
                id = input("Enter ID to delete: ")
                manager.delete_student(id)
            elif choice == 4:
                manager.view_list()
            elif choice == 5:
                print("Exiting program...")
                break
            else:
                print("Invalid choice!")
        except ValueError:
            print("Please enter a valid number.")
if __name__ == "__main__":
    main()
