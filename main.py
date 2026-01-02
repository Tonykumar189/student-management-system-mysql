import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1525@Tony",
    database="student_db"
)

cursor = conn.cursor()

def add_student():
    id = int(input("Enter ID: "))
    name = input("Enter Name: ")
    marks = int(input("Enter Marks: "))

    cursor.execute(
        "INSERT INTO students (id, name, marks) VALUES (%s, %s, %s)",
        (id, name, marks)
    )
    conn.commit()
    print("Student added\n")


def view_students():
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()

    print("\nID  Name  Marks")
    print("----------------")
    for r in rows:
        print(r[0], r[1], r[2])
    print()


def update_student():
    id = int(input("Enter ID to update: "))
    marks = int(input("Enter new marks: "))

    cursor.execute(
        "UPDATE students SET marks=%s WHERE id=%s",
        (marks, id)
    )
    conn.commit()
    print("Student updated\n")


def delete_student():
    id = int(input("Enter ID to delete: "))

    cursor.execute(
        "DELETE FROM students WHERE id=%s",
        (id,)
    )
    conn.commit()
    print("Student deleted\n")


while True:
    print("=== Student Management System (MySQL) ===")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        update_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        break
    else:
        print("Invalid choice\n")

conn.close()