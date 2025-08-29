import tkinter as tk

def add_task():
    task = task_entry.get()
    if task:
        task_number = task_listbox.size() + 1
        task_listbox.insert(tk.END, f"{task_number}. [ ] {task}")
        task_entry.delete(0, tk.END)

def delete_task():
    selected_task = task_listbox.curselection()
    if selected_task:
        task_listbox.delete(selected_task)
        renumber_tasks()

def mark_task():
    selected_task = task_listbox.curselection()
    if selected_task:
        index = selected_task[0]
        task_text = task_listbox.get(index)
        if "[ ]" in task_text:
            task_text = task_text.replace("[ ]", "[✔]")
            task_listbox.itemconfig(index, bg="DarkOrchid")
        elif "[✔]" in task_text:
            task_text = task_text.replace("[✔]", "[ ]")
            task_listbox.itemconfig(index, bg="lavender")
        task_listbox.delete(index)
        task_listbox.insert(index, task_text)

def renumber_tasks():
    tasks = task_listbox.get(0, tk.END)
    task_listbox.delete(0, tk.END)
    for index, task in enumerate(tasks):
        task_text = task.split(". ", 1)[-1]
        task_listbox.insert(tk.END, f"{index + 1}. {task_text}")
        if "[✔]" in task:
            task_listbox.itemconfig(index, bg="DarkOrchid")

root = tk.Tk()
root.title("TO-DO LIST")
root.config(background="lavender")

label_1 = tk.Label(root, text="Введите вашу задачу", bg="lavender")
label_1.pack()

task_entry = tk.Entry(root, width=40, bg="grey100", fg="grey0")
task_entry.pack()

button_frame = tk.Frame(root, bg="lavender")
button_frame.pack(pady=5)

button1 = tk.Button(button_frame, text="Добавить задачу", bg="deep pink", command=add_task)
button2 = tk.Button(button_frame, text="Удалить задачу", bg="deep pink", command=delete_task)
button3 = tk.Button(button_frame, text="Задача исполнена", bg="deep pink", command=mark_task)

button1.pack(side=tk.LEFT, padx=5)
button2.pack(side=tk.LEFT, padx=5)
button3.pack(side=tk.LEFT, padx=5)

label_2 = tk.Label(root, text="СПИСОК ЗАДАЧ", bg="lavender", fg="deep pink")
label_2.pack(pady=10)

task_listbox = tk.Listbox(root, height=20, width=60, bg="lavender", highlightthickness=0, bd=0)
task_listbox.pack(pady=5)

root.mainloop()