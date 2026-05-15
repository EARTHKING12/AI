
//# 6.2   Implement Expert System for Hospitals and medical facilities.


import tkinter as tk
from tkinter import ttk, messagebox


def get_recommendation():
    result = ""

    if injury_var.get():
        result = "Trauma Center\nOrthopedic\nIbuprofen"

    elif chest_var.get():
        result = "Cardiac Hospital (URGENT)\nCardiologist\nAspirin (if advised)"

    elif bp_var.get():
        result = "General Hospital\nPhysician\nBP Check Required"

    elif diabetes_var.get():
        result = "Endocrinology Clinic\nEndocrinologist\nSugar Test Needed"

    elif stomach_var.get():
        result = "Gastro Clinic\nGastroenterologist\nORS / Antacid"

    elif vomiting_var.get():
        result = "General Hospital\nPhysician\nORS"

    elif diarrhea_var.get():
        result = "General Hospital\nPhysician\nORS"

    elif allergy_var.get():
        result = "Clinic\nPhysician\nCetirizine"

    elif eye_var.get():
        result = "Eye Hospital\nOphthalmologist\nEye Drops"

    elif headache_var.get():
        result = "General Hospital\nPhysician\nParacetamol"

    elif cough_var.get():
        result = "General Hospital\nPhysician\nCough Syrup"

    elif fever_var.get():
        result = "General Hospital\nPhysician\nParacetamol"

    else:
        result = "Multi-specialty Hospital\nGeneral Checkup Needed"

    messagebox.showinfo("Recommendation", result)


# Window
root = tk.Tk()
root.title("Smart Medical Expert System")
root.geometry("520x600")
root.configure(bg="#eef2f7")

style = ttk.Style()
style.theme_use("clam")

style.configure("TLabel", background="#eef2f7", font=("Segoe UI", 11))
style.configure("Header.TLabel", font=("Segoe UI", 18, "bold"))
style.configure("TCheckbutton", background="#eef2f7", font=("Segoe UI", 10))

ttk.Label(root, text="Medical Expert System", style="Header.TLabel").pack(pady=15)

frame = tk.Frame(root, bg="white", bd=2, relief="ridge")
frame.pack(padx=20, pady=10, fill="both", expand=True)

tk.Label(
    frame,
    text="Select Symptoms",
    bg="white",
    font=("Segoe UI", 12, "bold")
).pack(pady=10)

# Variables
fever_var = tk.BooleanVar()
injury_var = tk.BooleanVar()
chest_var = tk.BooleanVar()
headache_var = tk.BooleanVar()
cough_var = tk.BooleanVar()
stomach_var = tk.BooleanVar()
vomiting_var = tk.BooleanVar()
diarrhea_var = tk.BooleanVar()
bp_var = tk.BooleanVar()
diabetes_var = tk.BooleanVar()
allergy_var = tk.BooleanVar()
eye_var = tk.BooleanVar()

# Options
options = [
    ("Fever", fever_var),
    ("Injury", injury_var),
    ("Chest Pain", chest_var),
    ("Headache", headache_var),
    ("Cough/Cold", cough_var),
    ("Stomach Pain", stomach_var),
    ("Vomiting", vomiting_var),
    ("Diarrhea", diarrhea_var),
    ("High Blood Pressure", bp_var),
    ("Diabetes Symptoms", diabetes_var),
    ("Allergy", allergy_var),
    ("Eye Problems", eye_var),
]

for text, var in options:
    ttk.Checkbutton(frame, text=text, variable=var).pack(
        anchor="w",
        padx=20,
        pady=4
    )

tk.Button(
    root,
    text="Get Recommendation",
    command=get_recommendation,
    bg="#007BFF",
    fg="white",
    font=("Segoe UI", 12, "bold"),
    relief="flat",
    padx=10,
    pady=10
).pack(pady=20)

ttk.Label(
    root,
    text="Not a substitute for doctor consultation"
).pack()

root.mainloop()