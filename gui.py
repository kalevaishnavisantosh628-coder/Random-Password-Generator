
import tkinter as tk
from tkinter import messagebox
import random
import string

def generate_password():
    try:
        length = int(length_entry.get())

        if length <= 0:
            messagebox.showerror("Error", "Enter a valid password length!")
            return

        characters = ""

        if letters_var.get():
            characters += string.ascii_letters

        if numbers_var.get():
            characters += string.digits

        if symbols_var.get():
            characters += string.punctuation

        if not characters:
            messagebox.showerror("Error", "Select at least one option!")
            return

        password = ''.join(
            random.choice(characters) for _ in range(length)
        )

        password_entry.delete(0, tk.END)
        password_entry.insert(0, password)

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number!")

def copy_password():
    password = password_entry.get()

    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        messagebox.showinfo("Success", "Password copied!")
    else:
        messagebox.showwarning("Warning", "Generate a password first!")

root = tk.Tk()
root.title("Random Password Generator")
root.geometry("450x500")
root.config(bg="#1e293b")
root.resizable(False, False)

title = tk.Label(
    root,
    text="PASSWORD GENERATOR",
    font=("Arial", 20, "bold"),
    bg="#1e293b",
    fg="white"
)
title.pack(pady=25)

tk.Label(
    root,
    text="Enter Password Length",
    font=("Arial", 12),
    bg="#1e293b",
    fg="white"
).pack()

length_entry = tk.Entry(root, font=("Arial", 14), justify="center")
length_entry.pack(pady=10)
length_entry.insert(0, "12")

letters_var = tk.BooleanVar(value=True)
numbers_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=True)

tk.Checkbutton(
    root, text="Include Letters", variable=letters_var,
    bg="#1e293b", fg="white", selectcolor="#334155",
    activebackground="#1e293b", activeforeground="white"
).pack(pady=5)

tk.Checkbutton(
    root, text="Include Numbers", variable=numbers_var,
    bg="#1e293b", fg="white", selectcolor="#334155",
    activebackground="#1e293b", activeforeground="white"
).pack(pady=5)

tk.Checkbutton(
    root, text="Include Symbols", variable=symbols_var,
    bg="#1e293b", fg="white", selectcolor="#334155",
    activebackground="#1e293b", activeforeground="white"
).pack(pady=5)

tk.Button(
    root, text="Generate Password",
    command=generate_password,
    font=("Arial", 12, "bold"),
    bg="#2563eb", fg="white",
    width=22
).pack(pady=20)

password_entry = tk.Entry(
    root, font=("Arial", 13), justify="center", width=30
)
password_entry.pack(pady=5)

tk.Button(
    root, text="Copy Password",
    command=copy_password,
    font=("Arial", 11),
    bg="#16a34a", fg="white",
    width=22
).pack(pady=15)

root.mainloop()
