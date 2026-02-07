import tkinter as tk
from datetime import date
from tkinter import messagebox

# Create main window
window = tk.Tk()
window.title("Age Calculator App")
window.geometry("400x400")

# Function to calculate age
def calculate_age():
    try:
        name = entry_name.get()
        day = int(entry_day.get())
        month = int(entry_month.get())
        year = int(entry_year.get())

        today = date.today()
        age = today.year - year

        # Adjust age if birthday has not occurred this year
        if (month, day) > (today.month, today.day):
            age -= 1

        result_label.config(
            text=f"Hello {name}!\nYou are {age} years old."
        )

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numbers for date, month, and year.")

# Heading
heading = tk.Label(window, text="Age Calculator", font=("Arial", 16, "bold"))
heading.grid(row=0, column=0, columnspan=2, pady=15)

# Name
label_name = tk.Label(window, text="Name:")
label_name.grid(row=1, column=0, padx=10, pady=10, sticky="e")

entry_name = tk.Entry(window)
entry_name.grid(row=1, column=1, padx=10, pady=10)

# Date
label_day = tk.Label(window, text="Date:")
label_day.grid(row=2, column=0, padx=10, pady=10, sticky="e")

entry_day = tk.Entry(window)
entry_day.grid(row=2, column=1, padx=10, pady=10)

# Month
label_month = tk.Label(window, text="Month:")
label_month.grid(row=3, column=0, padx=10, pady=10, sticky="e")

entry_month = tk.Entry(window)
entry_month.grid(row=3, column=1, padx=10, pady=10)

# Year
label_year = tk.Label(window, text="Year:")
label_year.grid(row=4, column=0, padx=10, pady=10, sticky="e")

entry_year = tk.Entry(window)
entry_year.grid(row=4, column=1, padx=10, pady=10)

# Button
calc_button = tk.Button(window, text="Calculate Age", command=calculate_age)
calc_button.grid(row=5, column=0, columnspan=2, pady=20)

# Result
result_label = tk.Label(window, text="", font=("Arial", 12))
result_label.grid(row=6, column=0, columnspan=2, pady=10)

# Run the application
window.mainloop()
