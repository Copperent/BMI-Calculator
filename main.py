import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

def calculate_bmi(weight, height):
    return weight / (height ** 2)

def determine_bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight", "underweight.png"
    elif bmi < 24.9:
        return "Normal weight", "normal.png"
    elif bmi < 29.9:
        return "Overweight", "overweight.png"
    else:
        return "Obesity", "obesity.png"

def on_calculate():
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())
        bmi = calculate_bmi(weight, height)
        category, image_file = determine_bmi_category(bmi)

        result_label.config(text=f"BMI: {bmi:.1f}\nCategory: {category}")

        image = Image.open(image_file)
        image = image.resize((100, 210), Image.LANCZOS)
        photo = ImageTk.PhotoImage(image)

        image_label.config(image=photo)
        image_label.image = photo  

    except ValueError:
        messagebox.showerror("Invalid input", "Please enter valid numbers for weight and height.")


root = tk.Tk()
root.title("BMI Calculator")
root.geometry("400x500")
root.resizable(False, False)

tk.Label(root, text="Weight (kg):").pack(pady=5)
weight_entry = tk.Entry(root)
weight_entry.pack(pady=5)

tk.Label(root, text="Height (m):").pack(pady=5)
height_entry = tk.Entry(root)
height_entry.pack(pady=5)

tk.Button(root, text="Calculate BMI", command=on_calculate).pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 14))
result_label.pack(pady=10)

image_label = tk.Label(root)
image_label.pack(pady=10)

root.mainloop()
