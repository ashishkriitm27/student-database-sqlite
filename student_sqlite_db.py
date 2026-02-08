import sqlite3


conn = sqlite3.connect("student.db")
cur = conn.cursor()


cur.execute("""
CREATE TABLE IF NOT EXISTS students (
    roll TEXT PRIMARY KEY,
    name TEXT,
    age INTEGER,
    house TEXT
)
""")
conn.commit()


def add_student():
    roll = input("Enter roll number: ")
    
    if roll =="":
        print("Please enter roll no.")
        add_student()

    cur.execute("SELECT roll FROM students WHERE roll = ?", (roll,))
    if cur.fetchone():
        print("Student already exists\n")
        return

    name = input("Enter name: ")
    age = input("Enter age: ")
    house = input("Enter house name: ")

    cur.execute(
        "INSERT INTO students VALUES (?, ?, ?, ?)",
        (roll, name, age, house)
    )
    conn.commit()
    print("Student added successfully\n")


def view_student():
    roll = input("Enter roll number: ")

    cur.execute("SELECT * FROM students WHERE roll = ?", (roll,))
    student = cur.fetchone()

    if student:
        print("\nStudent Details")
        print("Roll:", student[0])
        print("Name:", student[1])
        print("Age:", student[2])
        print("House:", student[3])
        print()
    else:
        print("Student not found\n")

def update_student():
    print("Roll number cannot be updated")
    roll = input("Enter roll number: ")

    cur.execute("SELECT * FROM students WHERE roll = ?", (roll,))
    if not cur.fetchone():
        print("Student not found\n")
        return

    print("\nWhat do you want to update?")
    print("1. Name")
    print("2. Age")
    print("3. House")
    print("4. All")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter new name: ")
        cur.execute("UPDATE students SET name=? WHERE roll=?", (name, roll))

    elif choice == "2":
        age = input("Enter new age: ")
        cur.execute("UPDATE students SET age=? WHERE roll=?", (age, roll))

    elif choice == "3":
        house = input("Enter new house: ")
        cur.execute("UPDATE students SET house=? WHERE roll=?", (house, roll))

    elif choice == "4":
        name = input("Enter new name: ")
        age = input("Enter new age: ")
        house = input("Enter new house: ")
        cur.execute(
            "UPDATE students SET name=?, age=?, house=? WHERE roll=?",
            (name, age, house, roll)
        )
    else:
        print("Invalid choice\n")
        return

    conn.commit()
    print("Student updated successfully\n")

def delete_student():
    roll = input("Enter roll number: ")

    cur.execute("SELECT * FROM students WHERE roll = ?", (roll,))
    if not cur.fetchone():
        print("Student not found\n")
        return

    cur.execute("DELETE FROM students WHERE roll = ?", (roll,))
    conn.commit()
    print("Student deleted successfully\n")


def show_all_students():
    cur.execute("SELECT * FROM students")
    students = cur.fetchall()

    if not students:
        print("No students available\n")
        return

    print("\nAll Students")
    for s in students:
        print("Roll:", s[0])
        print("Name:", s[1])
        print("Age:", s[2])
        print("House:", s[3])
        print("--------------")
    print()


while True:
    print("==== Student Database (SQLite) ====")
    print("1. Add Student")
    print("2. View Student")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Show All Students")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_student()
    elif choice == "3":
        update_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        show_all_students()
    elif choice == "6":
        conn.close()
        print("Program closed")
        break
    else:
        print("Invalid choice\n")
