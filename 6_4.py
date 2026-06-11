from tkinter import *

def add_task():
    task = task_entry.get()
    if task != "":
        task_listbox.insert(END, task)
        task_entry.delete(0, END)

def delete_task():
    selected = task_listbox.curselection()
    if selected:
        task_listbox.delete(selected)

def clear_tasks():
    task_listbox.delete(0, END)

root = Tk()
root.title("To-Do List Application")
root.geometry("400x400")

Label(root, text="Enter Task:", font=("Arial", 12)).pack(pady=5)

task_entry = Entry(root, width=30, font=("Arial", 12))
task_entry.pack(pady=5)

Button(root, text="Add Task", command=add_task).pack(pady=5)

task_listbox = Listbox(root, width=40, height=10)
task_listbox.pack(pady=10)

Button(root, text="Delete Selected Task", command=delete_task).pack(pady=5)

Button(root, text="Clear All Tasks", command=clear_tasks).pack(pady=5)

root.mainloop()