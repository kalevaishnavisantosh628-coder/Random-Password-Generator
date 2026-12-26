
import tkinter as tk
from tkinter import messagebox

password_history = []

def add_password():
    password = password_entry.get()

    if not password:
        messagebox.showwarning("Warning", "Enter a password first!")
        return

    password_history.append(password)
    update_history()
    password_entry.delete(0, tk.END)

def update_history():
    history_list.delete(0, tk.END)

    for index, password in enumerate(password_history, start=1):
        history_list.insert(
            tk.END, f"{index}. {password}"
        )

def clear_history():
    password_history.clear()
    update_history()

root = tk.Tk()
root.title("Password History")
root.geometry("450x500")
root.config(bg="#1e293b")
root.resizable(False, False)

title = tk.Label(
    root,
    text="PASSWORD HISTORY",
    font=("Arial", 20, "bold"),
    bg="#1e293b",
    fg="white"
)
title.pack(pady=25)

password_entry = tk.Entry(
    root, font=("Arial", 13), width=30,
    justify="center"
)
password_entry.pack(pady=10)

tk.Button(
    root,
    text="Add Password",
    command=add_password,
    bg="#2563eb",
    fg="white",
    font=("Arial", 11, "bold"),
    width=20
).pack(pady=10)

history_list = tk.Listbox(
    root,
    font=("Arial", 12),
    width=38,
    height=12
)
history_list.pack(pady=15)

tk.Button(
    root,
    text="Clear History",
    command=clear_history,
    bg="#dc2626",
    fg="white",
    font=("Arial", 11, "bold"),
    width=20
).pack(pady=10)

root.mainloop()
