import tkinter as tk
from tkinter import messagebox

def calculate():
    name = entry_name.get()
    color = entry_color.get()
    birth_year = entry_birth_year.get()
    weight_str = entry_weight.get()
    units = entry_units.get().strip().capitalize()  # normalize input
    
    # Basic validation
    if not name or not color or not birth_year or not weight_str or not units:
        messagebox.showerror("Input error", "Please fill in all fields")
        return

    try:
        birth_year = int(birth_year)
    except ValueError:
        messagebox.showerror("Input error", "Birth year must be a number")
        return

    try:
        weight = float(weight_str)
    except ValueError:
        messagebox.showerror("Input error", "Weight must be a number")
        return

    age = 2025 - birth_year
    
    # Weight conversion
    if units == "Kg":
        weight_result = weight / 0.48
        weight_message = f"Your weight in Lbs is approximately {weight_result:.2f}"
    elif units == "Lbs":
        weight_result = round(weight * 0.48)
        weight_message = f"Your weight in Kg is approximately {weight_result}"
    else:
        messagebox.showerror("Input error", "Units must be 'Kg' or 'Lbs'")
        return

    result_text = f"{name} likes the color {color}.\nYou are {age} years old.\n{weight_message}"
    messagebox.showinfo("Result", result_text)

# Create main window
root = tk.Tk()
root.title("User Info")

# Labels and entry boxes
tk.Label(root, text="Name:").grid(row=0, column=0, sticky="e")
entry_name = tk.Entry(root)
entry_name.grid(row=0, column=1)

tk.Label(root, text="Favourite color:").grid(row=1, column=0, sticky="e")
entry_color = tk.Entry(root)
entry_color.grid(row=1, column=1)

tk.Label(root, text="Birth year:").grid(row=2, column=0, sticky="e")
entry_birth_year = tk.Entry(root)
entry_birth_year.grid(row=2, column=1)

tk.Label(root, text="Weight:").grid(row=3, column=0, sticky="e")
entry_weight = tk.Entry(root)
entry_weight.grid(row=3, column=1)

tk.Label(root, text="Units (Kg or Lbs):").grid(row=4, column=0, sticky="e")
entry_units = tk.Entry(root)
entry_units.grid(row=4, column=1)

# Submit button
btn = tk.Button(root, text="Submit", command=calculate)
btn.grid(row=5, column=0, columnspan=2)

root.mainloop()

