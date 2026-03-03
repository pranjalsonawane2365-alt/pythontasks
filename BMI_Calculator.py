import tkinter as tk
from tkinter import ttk
from tkinter import messagebox


# ---------------- BMI CALCULATION ---------------- #

def calculate_bmi(weight, height):
    return weight / (height ** 2)


def get_bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal Weight"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"


def get_weight_range(height):
    lower = 18.5 * (height ** 2)
    upper = 24.9 * (height ** 2)
    return lower, upper


def get_height_range(weight):
    lower = (weight / 24.9) ** 0.5
    upper = (weight / 18.5) ** 0.5
    return lower, upper


# ---------------- SAFE CALCULATE FUNCTION ---------------- #

def calculate():
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())

        if weight <= 0 or height <= 0:
            raise ValueError

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid positive numbers.")
        return

    # Convert Units
    if weight_unit_var.get() == "lbs":
        weight *= 0.453592

    if height_unit_var.get() == "feet":
        height *= 0.3048

    bmi = calculate_bmi(weight, height)
    category = get_bmi_category(bmi)

    bmi_label.config(text=f"BMI: {bmi:.2f}")
    category_label.config(text=f"Category: {category}")

    weight_range = get_weight_range(height)
    height_range = get_height_range(weight)

    weight_range_label.config(
        text=f"Suggested Weight Range: {weight_range[0]:.2f} - {weight_range[1]:.2f} kg"
    )

    height_range_label.config(
        text=f"Suggested Height Range: {height_range[0]:.2f} - {height_range[1]:.2f} meters"
    )


# ---------------- UI DESIGN ---------------- #

root = tk.Tk()
root.title("BMI Calculator")
root.geometry("500x350")
root.resizable(False, False)

main_frame = ttk.Frame(root, padding=20)
main_frame.pack(expand=True, fill="both")

# Weight
ttk.Label(main_frame, text="Weight:", font=("Helvetica", 12)).grid(row=0, column=0, sticky="w")

weight_entry = ttk.Entry(main_frame)
weight_entry.grid(row=0, column=1, padx=5)

weight_unit_var = tk.StringVar(value="kgs")
weight_unit_combo = ttk.Combobox(
    main_frame,
    textvariable=weight_unit_var,
    values=("kgs", "lbs"),
    state="readonly",
    width=6
)
weight_unit_combo.grid(row=0, column=2)

# Height
ttk.Label(main_frame, text="Height:", font=("Helvetica", 12)).grid(row=1, column=0, sticky="w")

height_entry = ttk.Entry(main_frame)
height_entry.grid(row=1, column=1, padx=5)

height_unit_var = tk.StringVar(value="meters")
height_unit_combo = ttk.Combobox(
    main_frame,
    textvariable=height_unit_var,
    values=("meters", "feet"),
    state="readonly",
    width=6
)
height_unit_combo.grid(row=1, column=2)

# Button
calculate_button = ttk.Button(main_frame, text="Calculate BMI", command=calculate)
calculate_button.grid(row=2, column=0, columnspan=3, pady=15)

# Results
bmi_label = ttk.Label(main_frame, text="BMI: ", font=("Helvetica", 12, "bold"))
bmi_label.grid(row=3, column=0, columnspan=3, sticky="w")

category_label = ttk.Label(main_frame, text="Category: ", font=("Helvetica", 12))
category_label.grid(row=4, column=0, columnspan=3, sticky="w")

weight_range_label = ttk.Label(main_frame, text="Suggested Weight Range: ")
weight_range_label.grid(row=5, column=0, columnspan=3, sticky="w")

height_range_label = ttk.Label(main_frame, text="Suggested Height Range: ")
height_range_label.grid(row=6, column=0, columnspan=3, sticky="w")

root.mainloop()