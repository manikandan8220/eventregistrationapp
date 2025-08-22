import tkinter as tk

# Function to register user
def register_user(event=None):
    name = name_entry.get().strip()
    email = email_entry.get().strip()
    
    if not name or not email:
        result_label.config(text="⚠ Please enter both Name and Email", fg="red")
    else:
        result_label.config(text=f"✅ {name} registered successfully with email {email}", fg="green")
        # Optional: clear entries after registration
        # name_entry.delete(0, tk.END)
        # email_entry.delete(0, tk.END)

# Function to clear input fields
def clear_fields():
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    result_label.config(text="")

# Main window
root = tk.Tk()
root.title("Event Registration")
root.geometry("400x300")
root.resizable(False, False)

# Optional: set window icon
# root.iconbitmap("icon.ico")

# Frame to group form fields
form_frame = tk.Frame(root, padx=20, pady=20)
form_frame.pack(pady=30, fill="both", expand=True)

# Name Label and Entry
name_label = tk.Label(form_frame, text="Name:")
name_label.grid(row=0, column=0, sticky="w", pady=(0,5))
name_entry = tk.Entry(form_frame, width=30)
name_entry.grid(row=0, column=1, pady=(0,5))

# Email Label and Entry
email_label = tk.Label(form_frame, text="Email:")
email_label.grid(row=1, column=0, sticky="w", pady=(0,5))
email_entry = tk.Entry(form_frame, width=30)
email_entry.grid(row=1, column=1, pady=(0,5))

# Bind Return (Enter) key to registration
name_entry.bind("<Return>", register_user)
email_entry.bind("<Return>", register_user)

# Register Button
register_btn = tk.Button(form_frame, text="Register", width=15, command=register_user)
register_btn.grid(row=2, column=0, pady=15)

# Clear Button
clear_btn = tk.Button(form_frame, text="Clear", width=15, command=clear_fields)
clear_btn.grid(row=2, column=1, pady=15)

# Result Label
result_label = tk.Label(root, text="", font=("Arial", 10))
result_label.pack(pady=10)

# Run the application
root.mainloop()
