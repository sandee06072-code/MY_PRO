import tkinter as tk
from tkinter import messagebox

# -----------------------------
# Prediction Logic (Pure Python)
# -----------------------------
def predict_disease():
    f = fever.get()
    c = cough.get()
    h = headache.get()
    fa = fatigue.get()

    # Simple rule-based logic
    if f == 1 and c == 1 and fa == 1:
        disease = "Flu"
        medicine = "Paracetamol, Rest, Drink fluids"
    elif c == 1 and f == 0:
        disease = "Cold"
        medicine = "Cough syrup, Steam inhalation"
    elif h == 1 and f == 0:
        disease = "Migraine"
        medicine = "Pain relievers, Rest in dark room"
    else:
        disease = "Unknown"
        medicine = "Consult a doctor"

    result_label.config(text=f"Disease: {disease}\nMedicine: {medicine}")

# -----------------------------
# GUI Setup
# -----------------------------
root = tk.Tk()
root.title("AI Doctor App")
root.geometry("400x350")

title = tk.Label(root, text="🩺 AI Doctor", font=("Arial", 16))
title.pack(pady=10)

# Variables
fever = tk.IntVar()
cough = tk.IntVar()
headache = tk.IntVar()
fatigue = tk.IntVar()

# Checkboxes
tk.Checkbutton(root, text="Fever", variable=fever).pack()
tk.Checkbutton(root, text="Cough", variable=cough).pack()
tk.Checkbutton(root, text="Headache", variable=headache).pack()
tk.Checkbutton(root, text="Fatigue", variable=fatigue).pack()

# Button
tk.Button(root, text="Predict Disease", command=predict_disease).pack(pady=15)

# Result Label
result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=10)

# Run App
root.mainloop()
