import tkinter as tk
from tkinter import messagebox
import string
import random

# Function to generate password
def generate_password():
    try:
        length = int(length_entry.get())
        if length <= 0:
            messagebox.showerror("Error", "Length must be greater than 0")
            return

        char_sets = []
        password_chars = []

        # Add selected character sets
        if lowercase_var.get():
            char_sets.append(string.ascii_lowercase)
            password_chars.append(random.choice(string.ascii_lowercase))
        if uppercase_var.get():
            char_sets.append(string.ascii_uppercase)
            password_chars.append(random.choice(string.ascii_uppercase))
        if digits_var.get():
            char_sets.append(string.digits)
            password_chars.append(random.choice(string.digits))
        if symbols_var.get():
            char_sets.append(string.punctuation)
            password_chars.append(random.choice(string.punctuation))

        if not char_sets:
            messagebox.showerror("Error", "Select at least one character type")
            return

        all_chars = "".join(char_sets)
        while len(password_chars) < length:
            password_chars.append(random.choice(all_chars))

        random.shuffle(password_chars)
        password = "".join(password_chars)

        password_output.delete(0, tk.END)
        password_output.insert(0, password)

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number for length")

# GUI setup
root = tk.Tk()
root.title("Password Generator")
root.geometry("400x300")
root.config(bg="lightblue")

# Length input
tk.Label(root, text="Password Length:", bg="lightblue").pack(pady=5)
length_entry = tk.Entry(root)
length_entry.pack()

# Options
lowercase_var = tk.BooleanVar()
uppercase_var = tk.BooleanVar()
digits_var = tk.BooleanVar()
symbols_var = tk.BooleanVar()

tk.Checkbutton(root, text="Include Lowercase", variable=lowercase_var, bg="lightblue").pack()
tk.Checkbutton(root, text="Include Uppercase", variable=uppercase_var, bg="lightblue").pack()
tk.Checkbutton(root, text="Include Digits", variable=digits_var, bg="lightblue").pack()
tk.Checkbutton(root, text="Include Symbols", variable=symbols_var, bg="lightblue").pack()

# Generate button
tk.Button(root, text="Generate Password", command=generate_password).pack(pady=10)

# Output field
password_output = tk.Entry(root, width=30)
password_output.pack()

root.mainloop()
