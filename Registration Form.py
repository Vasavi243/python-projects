import tkinter as tk
from tkinter import messagebox

def save_data():
    name = entry_name.get()
    email = entry_email.get()
    
    if name and email:
        # For now, we'll just print it and show a success message
        print(f"Registration Successful: {name}, {email}")
        messagebox.showinfo("Success", "Registration Complete!")
    else:
        messagebox.showwarning("Error", "Please fill in all fields")

# Initialize the window
root = tk.Tk()
root.title("Registration Form")
root.geometry("300x200")

# UI Elements
tk.Label(root, text="Full Name:").pack(pady=5)
entry_name = tk.Entry(root)
entry_name.pack()

tk.Label(root, text="Email:").pack(pady=5)
entry_email = tk.Entry(root)
entry_email.pack()

tk.Button(root, text="Submit", command=save_data).pack(pady=20)

root.mainloop()
