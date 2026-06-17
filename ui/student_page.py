import tkinter as tk
import sqlite3
import customtkinter as ctk

# Database Connection
conn = sqlite3.connect("ngo.db")
cursor = conn.cursor()
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")
# Create Window
root = ctk.CTk()

root.title("NayePankh Student Management")
root.geometry("1000x700")
root.resizable(False, False)
# Heading
title_label = ctk.CTkLabel(
    root,
    text="Student Management System",
    font=("Arial", 24)
)
title_label.pack(pady=20)

# Name
name_label = ctk.CTkLabel(root, text="Name")
name_label.pack()

name_entry = ctk.CTkEntry(root, width=250)
name_entry.pack(pady=5)

# Age
age_label = ctk.CTkLabel(root, text="Age")
age_label.pack()

age_entry = ctk.CTkEntry(root, width=250)
age_entry.pack(pady=5)

# Course
course_label = ctk.CTkLabel(root, text="Course")
course_label.pack()

course_entry = ctk.CTkEntry(root, width=250)
course_entry.pack(pady=5)

# Search Student

search_label = ctk.CTkLabel(root, text="Search Student")
search_label.pack()

search_entry = ctk.CTkEntry(root, width=250)
search_entry.pack(pady=5)

delete_label = ctk.CTkLabel(root, text="Student ID to Delete")
delete_label.pack()

delete_entry = ctk.CTkEntry(root, width=250)
delete_entry.pack(pady=5)

update_id_label = ctk.CTkLabel(root, text="Student ID to Update")
update_id_label.pack()

update_id_entry = ctk.CTkEntry(root, width=250)
update_id_entry.pack(pady=5)

# Add Student Function
def add_student():

    name = name_entry.get()
    age = age_entry.get()
    course = course_entry.get()

    if name == "" or age == "" or course == "":
        print("Please fill all fields")
        return

    cursor.execute(
        """
        INSERT INTO students(name, age, course)
        VALUES (?, ?, ?)
        """,
        (name, age, course)
    )

    conn.commit()
    display_students()

    print("Student Added Successfully!")

    # Clear fields
    name_entry.delete(0, "end")
    age_entry.delete(0, "end")
    course_entry.delete(0, "end")

def search_student():

    keyword = search_entry.get()

    result_box.delete("1.0", tk.END)

    cursor.execute(
        "SELECT * FROM students WHERE name LIKE ?",
        ('%' + keyword + '%',)
    )

    results = cursor.fetchall()

    for student in results:
        result_box.insert(
            tk.END,
            str(student) + "\n"
        )

    
        
def display_students():

    result_box.delete("1.0", tk.END)

    cursor.execute(
        "SELECT * FROM students"
    )

    students = cursor.fetchall()

    for student in students:
        result_box.insert(
            tk.END,
            str(student) + "\n"
        )
        
def delete_student():

    student_id = delete_entry.get()

    if student_id == "":
        return

    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (student_id,)
    )

    conn.commit()

    display_students()

    delete_entry.delete(0, "end")

    print("Student Deleted")       
    
def update_student():

    student_id = update_id_entry.get()

    name = name_entry.get()
    age = age_entry.get()
    course = course_entry.get()

    if student_id == "":
        print("Enter Student ID")
        return

    cursor.execute(
        """
        UPDATE students
        SET name=?, age=?, course=?
        WHERE id=?
        """,
        (name, age, course, student_id)
    )

    conn.commit()

    display_students()

    print("Student Updated Successfully!")

    update_id_entry.delete(0, "end")
        
# Add Student Button
add_btn = ctk.CTkButton(
    root,
    text="Add Student",
    command=add_student
)
add_btn.pack(pady=20)

search_btn = ctk.CTkButton(
    root,
    text="Search Student",
    command=search_student
)

search_btn.pack(pady=10)

delete_btn = ctk.CTkButton(
    root,
    text="Delete Student",
    command=delete_student
)

delete_btn.pack(pady=10)

update_btn = ctk.CTkButton(
    root,
    text="Update Student",
    command=update_student
)

update_btn.pack(pady=10)

display_btn = ctk.CTkButton(
    root,
    text="Show All Students",
    command=display_students
)

display_btn.pack(pady=10)

result_box = tk.Text(
    root,
    height=10,
    width=60
)

result_box.pack(pady=10)

# Run Application
root.mainloop()

# Close Database
conn.close()