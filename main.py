import tkinter as tk
from pathlib import Path
from tkinter import messagebox
import json

FILE_PATH = Path("task.json")

edit_index = None

root = tk.Tk()
priority_var = tk.StringVar(value="Medium")
# -- Gets app window to   open --
root.geometry('500x600')
root.resizable(0,0)
root.configure(bg="#1e1e1e")

root.title("To-Do List")

input_frame = tk.Frame(root, bg="#1e1e1e")
input_frame.pack(fill="x")
priority_menu = tk.OptionMenu(input_frame, priority_var, "High", "Medium", "Low")
priority_menu.pack(side="right", padx=5)

task_input = tk.Entry(input_frame, font=("Arial", 14), bg="#2d2d2d", fg="white", insertbackground="white")
task_input.pack(side="left", fill="x", expand=True, padx=5, pady=5)
task_input.bind("<Return>", lambda event: add_task())
task_input.focus()

button_frame = tk.Frame(root, bg="#1e1e1e")
button_frame.pack(fill="x", pady=5)

button_style = {
    "font": ("Arial", 12),
    "fg": "white", 
    "bd": 0, 
    "padx": 10, 
    "pady": 5,
    "relief": "flat",
    "activebackground": "#555555",
    "highlightthickness": 0
}

def add_task():
    global edit_index

    task = task_input.get()

    if task.strip() != "":

        task = task.replace("🔴 ", "").replace("🟡 ", "").replace("🟢 ", "")

        priority = priority_var.get()

        if priority == "High":
            task = "🔴 " + task
        elif priority == "Medium":
            task = "🟡 " + task
        else:
            task = "🟢 " + task

        if edit_index is not None:
            listbox.delete(edit_index)
            listbox.insert(edit_index, task)
            edit_index = None
        else:
            listbox.insert(tk.END, task)
        task_input.delete(0, tk.END)
        add_button.config(text="Add")
        save_task()

def delete_task():
    selected = listbox.curselection()
    if selected:
        confirm = messagebox.askyesno("Confirm", "Delete selected task?")
        if confirm:
            listbox.delete(selected[0])
            save_task()

def mark_complete():
    selected = listbox.curselection()
    if selected:
        index = selected[0]
        task = listbox.get(index)
        if not task.startswith("✔️"):
            new_task = "✔️ " + task
            listbox.delete(index)
            listbox.insert(index, new_task)
            save_task()

def clear_all():
    confirm = messagebox.askyesno("Confirm", "Are you sure you want to delete all tasks?")

    if confirm:
        listbox.delete(0, tk.END)
        save_task()

def save_task():
    tasks = []

    for item in listbox.get(0, tk.END):
        completed = item.startswith("✔️")
        # clean text
        clean = item.replace("✔️ ", "").replace("🔴 ", "").replace("🟡 ", "").replace("🟢 ", "")
        # detect priority
        if "🔴" in item:
            priority = "High"
        elif "🟡" in item:
            priority = "Medium"
        else:
            priority = "Low"
        tasks.append({
            "task": clean,
            "priority": priority,
            "completed": completed
        })

    with open (FILE_PATH, "w") as file:
        json.dump(tasks, file, indent=4)

def edit_task():
    global edit_index

    selected = listbox.curselection()
    if selected:
        edit_index = selected[0]
        task = listbox.get(edit_index)
        task = task.replace("🔴 ", "").replace("🟡 ", "").replace("🟢 ", "").replace("✔️ ", "")
        task_input.delete(0, tk.END)
        task_input.insert(0, task)

        add_button.config(text="Save")
        

add_button = tk.Button(button_frame, text="Add", command=add_task, **button_style)
add_button.pack(side="left", padx=5, pady=5)


delete_button = tk.Button(button_frame, text="Delete", command=delete_task, **button_style, bg="#ff4d4d")
delete_button.pack(side="left", padx=5, pady=5)

clear_button = tk.Button(button_frame, text="Clear All", command=clear_all, **button_style, bg="#ff944d",)
clear_button.pack(side="left", padx=5, pady=5)

mark_button = tk.Button(button_frame, text="Mark Complete", command=mark_complete, **button_style, bg="#4caf50")
mark_button.pack(side="left", padx=5, pady=5)

edit_button = tk.Button(button_frame, text="Edit", command=edit_task, **button_style, bg="#4da6ff")
edit_button.pack(side="left", padx=5, pady=5)

listbox = tk.Listbox(root, font=("Arial", 14), bg="#2d2d2d", fg="white", selectbackground="#4caf50", bd=0)
listbox.pack(fill="both",expand=True, padx=10, pady=10)


def load_tasks():
    if FILE_PATH.exists():
        with open(FILE_PATH, "r") as file:
            tasks = json.load(file)

            for task_data in tasks:
                task = task_data ["task"]
                priority = task_data["priority"]
                completed = task_data["completed"]

                # rebuilding display
                if priority == "High":
                    task = "🔴 " + task
                elif priority == "Medium":
                    task = "🟡 " + task
                else:
                    task = "🟢 " + task
                if completed:
                    task = "✔️ " + task

                listbox.insert(tk.END, task)
load_tasks()


root.mainloop()
