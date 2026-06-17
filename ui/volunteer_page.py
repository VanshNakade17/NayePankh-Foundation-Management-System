import tkinter as tk
import sqlite3
import customtkinter as ctk

# Database Connection
conn = sqlite3.connect("ngo.db")
cursor = conn.cursor()
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")
# Window
root = ctk.CTk()

root.title("Volunteer Management")
root.geometry("800x700")

# Heading
title_label = ctk.CTkLabel(
    root,
    text="Volunteer Management System",
    font=("Arial", 24)
)

title_label.pack(pady=20)

# Name
name_label = ctk.CTkLabel(root, text="Volunteer Name")
name_label.pack()

name_entry = ctk.CTkEntry(root, width=250)
name_entry.pack(pady=5)

# Phone
phone_label = ctk.CTkLabel(root, text="Phone Number")
phone_label.pack()

phone_entry = ctk.CTkEntry(root, width=250)
phone_entry.pack(pady=5)

# Hours
hours_label = ctk.CTkLabel(root, text="Volunteer Hours")
hours_label.pack()

hours_entry = ctk.CTkEntry(root, width=250)
hours_entry.pack(pady=5)

search_label = ctk.CTkLabel(root, text="Search Volunteer Name")
search_label.pack()

search_entry = ctk.CTkEntry(root, width=250)
search_entry.pack(pady=5)

delete_label = ctk.CTkLabel(root, text="Volunteer ID to Delete")
delete_label.pack()

delete_entry = ctk.CTkEntry(root, width=250)
delete_entry.pack(pady=5)

update_label = ctk.CTkLabel(root, text="Volunteer ID to Update")
update_label.pack()

update_entry = ctk.CTkEntry(root, width=250)
update_entry.pack(pady=5)

def add_volunteer():

    name = name_entry.get()
    phone = phone_entry.get()
    hours = hours_entry.get()

    if name == "" or phone == "" or hours == "":
        print("Please fill all fields")
        return

    cursor.execute(
        """
        INSERT INTO volunteers(name, phone, hours)
        VALUES (?, ?, ?)
        """,
        (name, phone, hours)
    )

    conn.commit()

    print("Volunteer Added Successfully!")

    name_entry.delete(0, "end")
    phone_entry.delete(0, "end")
    hours_entry.delete(0, "end")
    
def display_volunteers():

    result_box.delete("1.0", tk.END)

    cursor.execute(
        "SELECT * FROM volunteers"
    )

    volunteers = cursor.fetchall()

    for volunteer in volunteers:
        result_box.insert(
            tk.END,
            str(volunteer) + "\n"
        )    
def search_volunteer():

    keyword = search_entry.get()

    result_box.delete("1.0", tk.END)

    cursor.execute(
        "SELECT * FROM volunteers WHERE name LIKE ?",
        ('%' + keyword + '%',)
    )

    volunteers = cursor.fetchall()

    for volunteer in volunteers:
        result_box.insert(
            tk.END,
            str(volunteer) + "\n"
        )

def delete_volunteer():

    volunteer_id = delete_entry.get()

    if volunteer_id == "":
        print("Enter Volunteer ID")
        return

    cursor.execute(
        "DELETE FROM volunteers WHERE id=?",
        (volunteer_id,)
    )

    conn.commit()

    display_volunteers()

    delete_entry.delete(0, "end")

    print("Volunteer Deleted Successfully!")  

def update_volunteer():

    volunteer_id = update_entry.get()

    name = name_entry.get()
    phone = phone_entry.get()
    hours = hours_entry.get()

    if volunteer_id == "":
        print("Enter Volunteer ID")
        return

    cursor.execute(
        """
        UPDATE volunteers
        SET name=?, phone=?, hours=?
        WHERE id=?
        """,
        (name, phone, hours, volunteer_id)
    )

    conn.commit()

    display_volunteers()

    update_entry.delete(0, "end")

    print("Volunteer Updated Successfully!")          
            
add_btn = ctk.CTkButton(
    root,
    text="Add Volunteer",
    command=add_volunteer
)

add_btn.pack(pady=20)

display_btn = ctk.CTkButton(
    root,
    text="Show All Volunteers",
    command=display_volunteers
)

display_btn.pack(pady=10)

result_box = tk.Text(
    root,
    height=10,
    width=60
)

result_box.pack(pady=10)

search_btn = ctk.CTkButton(
    root,
    text="Search Volunteer",
    command=search_volunteer
)

search_btn.pack(pady=10)

delete_btn = ctk.CTkButton(
    root,
    text="Delete Volunteer",
    command=delete_volunteer
)

delete_btn.pack(pady=10)

update_btn = ctk.CTkButton(
    root,
    text="Update Volunteer",
    command=update_volunteer
)

update_btn.pack(pady=10)

root.mainloop()