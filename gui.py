
import tkinter as tk
from tkinter import messagebox
import secrets
import string

password_history = []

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
            secrets.choice(characters) for _ in range(length)
        )

        password_entry.config(show="")
        show_var.set(False)
        password_entry.delete(0, tk.END)
        password_entry.insert(0, password)

        check_strength(password)

        password_history.insert(0, password)
        update_history()

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number!")

def check_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1

    if score <= 2:
        strength_label.config(text="Strength: Weak")
    elif score <= 4:
        strength_label.config(text="Strength: Medium")
    else:
        strength_label.config(text="Strength: Strong")

def copy_password():
    password = password_entry.get()

    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        messagebox.showinfo("Success", "Password copied!")
    else:
        messagebox.showwarning("Warning", "Generate a password first!")

def toggle_password():
    if show_var.get():
        password_entry.config(show="")
    else:
        password_entry.config(show="*")

def clear_fields():
    length_entry.delete(0, tk.END)
    length_entry.insert(0, "12")
    password_entry.delete(0, tk.END)
    password_entry.config(show="*")
    show_var.set(False)
    strength_label.config(text="Strength: Not generated")

def update_history():
    history_list.delete(0, tk.END)

    for index, password in enumerate(password_history, start=1):
        history_list.insert(tk.END, f"{index}. {password}")

def clear_history():
    password_history.clear()
    update_history()

root = tk.Tk()
root.title("Random Password Generator")
root.geometry("500x850")
root.config(bg="#1e293b")
root.resizable(False, False)

title = tk.Label(
    root,
    text="PASSWORD GENERATOR",
    font=("Arial", 20, "bold"),
    bg="#1e293b",
    fg="white"
)
title.pack(pady=20)

tk.Label(
    root,
    text="Enter Password Length",
    font=("Arial", 12),
    bg="#1e293b",
    fg="white"
).pack()

length_entry = tk.Entry(
    root, font=("Arial", 14), justify="center"
)
length_entry.pack(pady=10)
length_entry.insert(0, "12")

letters_var = tk.BooleanVar(value=True)
numbers_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=True)

tk.Checkbutton(
    root, text="Include Letters", variable=letters_var,
    bg="#1e293b", fg="white", selectcolor="#334155",
    activebackground="#1e293b", activeforeground="white"
).pack(pady=4)

tk.Checkbutton(
    root, text="Include Numbers", variable=numbers_var,
    bg="#1e293b", fg="white", selectcolor="#334155",
    activebackground="#1e293b", activeforeground="white"
).pack(pady=4)

tk.Checkbutton(
    root, text="Include Symbols", variable=symbols_var,
    bg="#1e293b", fg="white", selectcolor="#334155",
    activebackground="#1e293b", activeforeground="white"
).pack(pady=4)

tk.Button(
    root, text="Generate Password",
    command=generate_password,
    font=("Arial", 12, "bold"),
    bg="#2563eb", fg="white",
    width=22
).pack(pady=15)

password_entry = tk.Entry(
    root, font=("Arial", 13), justify="center",
    width=30, show="*"
)
password_entry.pack(pady=5)

show_var = tk.BooleanVar(value=False)

tk.Checkbutton(
    root, text="Show Password",
    variable=show_var,
    command=toggle_password,
    bg="#1e293b", fg="white",
    selectcolor="#334155",
    activebackground="#1e293b",
    activeforeground="white"
).pack(pady=5)

strength_label = tk.Label(
    root,
    text="Strength: Not generated",
    font=("Arial", 12, "bold"),
    bg="#1e293b",
    fg="white"
)
strength_label.pack(pady=8)

tk.Button(
    root, text="Copy Password",
    command=copy_password,
    font=("Arial", 11),
    bg="#16a34a", fg="white",
    width=22
).pack(pady=8)

tk.Button(
    root, text="Clear",
    command=clear_fields,
    font=("Arial", 11, "bold"),
    bg="#dc2626", fg="white",
    width=22
).pack(pady=5)

tk.Label(
    root,
    text="PASSWORD HISTORY",
    font=("Arial", 15, "bold"),
    bg="#1e293b",
    fg="white"
).pack(pady=12)

history_list = tk.Listbox(
    root,
    font=("Arial", 11),
    width=42,
    height=7
)
history_list.pack(pady=5)

tk.Button(
    root,
    text="Clear History",
    command=clear_history,
    font=("Arial", 10, "bold"),
    bg="#f97316",
    fg="white",
    width=22
).pack(pady=10)

root.mainloop()
