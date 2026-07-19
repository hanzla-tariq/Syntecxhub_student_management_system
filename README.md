# 🎓 Student Management System

A simple **command-line Student Management System** built with Python. The application allows users to manage student records by adding, updating, deleting, and viewing student information. Student data is stored permanently in a **CSV file**, making it lightweight and easy to use without requiring a database.

---

## ✨ Features

- ➕ Add new student records
- ✏️ Update existing student information
- 🗑️ Delete student records
- 📋 View all students
- 💾 Persistent data storage using CSV
- 🆔 Unique Student ID validation
- ✅ Automatic CSV file creation
- ⚠️ Input validation and error handling

---

## 📋 Requirements

- 🐍 Python 3.x
- 📦 No external libraries required (uses Python's built-in `csv` and `os` modules)

---

## 🚀 How to Run

1. Make sure **Python 3** is installed on your system.
2. Download or clone this repository.
3. Open a terminal or command prompt.
4. Navigate to the project folder.
5. Run the program:

```bash
python student_management_system.py
```

> **Note:** If your system uses `python3` instead of `python`, run:

```bash
python3 student_management_system.py
```

---

## 📂 Data Storage

The application automatically creates a file named:

```text
student.csv
```

This file stores all student records in the following format:

| ID | Name | Grade |
|----|------|-------|
| 101 | Ali | A |
| 102 | Ahmed | B+ |

---

## 💻 Example Usage

```text
--- Student Management System ---

1. Add a student
2. Update a student
3. Delete a student
4. View student list
5. Exit

Enter your choice: 1

Enter ID: 101
Enter name: Ali
Enter grade: A

Student added successfully!
```

---

## 📁 Project Structure

```text
Student-Management-System/
│
├── student_management_system.py
├── student.csv
└── README.md
```

---

## ⚙️ Classes & Methods

### 👨‍🎓 Student Class

Represents a student with the following attributes:

- 🆔 Student ID
- 👤 Name
- 📊 Grade

### 🛠️ Manager Class

Handles all student record operations.

| Method | Purpose |
|--------|---------|
| `read_all_students()` | 📖 Reads all student records from the CSV file |
| `write_all_students()` | 💾 Saves all student records to the CSV file |
| `is_unique_id()` | ✅ Checks whether a student ID already exists |
| `add_a_student()` | ➕ Adds a new student |
| `view_list()` | 📋 Displays all student records |
| `update_student()` | ✏️ Updates an existing student's information |
| `delete_student()` | 🗑️ Deletes a student record |

---

## 🛡️ Error Handling

The system safely handles:

- ⚠️ Invalid menu selections
- 🔢 Non-numeric input where numbers are required
- 🆔 Duplicate Student IDs
- ❌ Updating a non-existent student
- ❌ Deleting a non-existent student
- 📂 Automatic creation of the CSV file if it doesn't exist

---

## 🚀 Future Improvements

- 🔍 Search students by ID or name
- 📈 Sort students by ID or grade
- 🎓 Calculate average grades
- 📝 Export records to Excel
- 🔐 User authentication
- 🗄️ Database integration (MySQL/SQLite)
- 🖥️ Graphical User Interface (GUI)
- 🌐 Web-based version using Flask or Django

---

## 👨‍💻 Author

**Muhammad Hanzla**

---

⭐ If you found this project useful, consider giving it a **star** on GitHub!
