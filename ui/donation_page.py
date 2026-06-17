import tkinter as tk
import sqlite3
import customtkinter as ctk

# Database Connection
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "ngo.db")

print("Using database:", DB_PATH)

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()
# Window
root = ctk.CTk()

root.title("Donation Management")
root.geometry("800x700")

# Heading
title_label = ctk.CTkLabel(
    root,
    text="Donation Management System",
    font=("Arial", 24)
)
title_label.pack(pady=20)

# Donor Name
name_label = ctk.CTkLabel(root, text="Donor Name")
name_label.pack()

name_entry = ctk.CTkEntry(root, width=250)
name_entry.pack(pady=5)

# Amount
amount_label = ctk.CTkLabel(root, text="Donation Amount")
amount_label.pack()

amount_entry = ctk.CTkEntry(root, width=250)
amount_entry.pack(pady=5)

# Date
date_label = ctk.CTkLabel(root, text="Date")
date_label.pack()

date_entry = ctk.CTkEntry(root, width=250)
date_entry.pack(pady=5)

def add_donation():

    donor_name = name_entry.get()
    amount = amount_entry.get()
    date = date_entry.get()

    if donor_name == "" or amount == "" or date == "":
        print("Fill all fields")
        return

    cursor.execute(
        """
        INSERT INTO donations(donor_name, amount, date)
        VALUES (?, ?, ?)
        """,
        (donor_name, amount, date)
    )

    conn.commit()

    print("Donation Added Successfully!")

    name_entry.delete(0, "end")
    amount_entry.delete(0, "end")
    date_entry.delete(0, "end")
    
add_btn = ctk.CTkButton(
    root,
    text="Add Donation",
    command=add_donation
)

add_btn.pack(pady=20)    

root.mainloop()

conn.close()