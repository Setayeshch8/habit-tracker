import tkinter as tk
from tkinter import messagebox
import json
import os
import matplotlib.pyplot as plt

DATA_FILE = "habits.json"

# Load or initialize habit data
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f)

# GUI setup
root = tk.Tk()
root.title("Habit Tracker")
root.geometry("400x500")
root.configure(bg="#fcefee")  # pastel pink background

habit_entry = tk.Entry(root, font=("Arial", 14))
habit_entry.pack(pady=10)

habit_listbox = tk.Listbox(root, font=("Arial", 12), width=30)
habit_listbox.pack(pady=10)

data = load_data()

# Populate listbox
for habit in data:
    habit_listbox.insert(tk.END, habit)

def add_habit():
    habit = habit_entry.get().strip()
    if habit and habit not in data:
        data[habit] = 0
        habit_listbox.insert(tk.END, habit)
        save_data(data)
        habit_entry.delete(0, tk.END)
    else:
        messagebox.showinfo("Oops", "Habit already exists or is empty.")

def mark_done():
    selected = habit_listbox.curselection()
    if selected:
        habit = habit_listbox.get(selected)
        data[habit] += 1
        save_data(data)
        messagebox.showinfo("Great!", f"Marked '{habit}' as done!")
    else:
        messagebox.showinfo("Oops", "Select a habit first.")

def show_chart():
    if data:
        habits = list(data.keys())
        counts = list(data.values())
        plt.figure(figsize=(6,4))
        plt.bar(habits, counts, color="#a3d2ca")  # pastel green bars
        plt.title("Habit Progress")
        plt.xlabel("Habits")
        plt.ylabel("Times Completed")
        plt.tight_layout()
        plt.show()
    else:
        messagebox.showinfo("No Data", "No habits to show yet.")

tk.Button(root, text="Add Habit", command=add_habit, bg="#ffb6b9", font=("Arial", 12)).pack(pady=5)
tk.Button(root, text="Mark as Done", command=mark_done, bg="#fae3d9", font=("Arial", 12)).pack(pady=5)
tk.Button(root, text="Show Chart", command=show_chart, bg="#bbded6", font=("Arial", 12)).pack(pady=5)

root.mainloop()