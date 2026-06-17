import customtkinter as ctk
import os
import sqlite3

conn = sqlite3.connect("ngo.db")
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM students")
student_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM volunteers")
volunteer_count = cursor.fetchone()[0]

conn.close()

root = ctk.CTk()

root.title("NayePankh Foundation Management System")
root.geometry("800x600")

title = ctk.CTkLabel(
    root,
    text="NayePankh Foundation Management System",
    font=("Arial", 28)
)
title.pack(pady=30)

student_label = ctk.CTkLabel(
    root,
    text=f"Total Students: {student_count}",
    font=("Arial", 18)
)
student_label.pack(pady=10)

volunteer_label = ctk.CTkLabel(
    root,
    text=f"Total Volunteers: {volunteer_count}",
    font=("Arial", 18)
)
volunteer_label.pack(pady=10)

def open_students():
    os.system("python ui/student_page.py")

def open_volunteers():
    os.system("python ui/volunteer_page.py")

student_btn = ctk.CTkButton(
    root,
    text="Student Management",
    command=open_students,
    width=250,
    height=50
)
student_btn.pack(pady=20)

volunteer_btn = ctk.CTkButton(
    root,
    text="Volunteer Management",
    command=open_volunteers,
    width=250,
    height=50
)
volunteer_btn.pack(pady=20)

exit_btn = ctk.CTkButton(
    root,
    text="Exit",
    command=root.destroy,
    width=250,
    height=50
)
exit_btn.pack(pady=20)

root.mainloop()