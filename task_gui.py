from tkinter import *
from tkinter import ttk
from task_functions import init_db, add_task, edit_task, delete_task, get_all_tasks

def run_gui():
    init_db()

    root = Tk()
    root.title("Task Tracker")
    root.geometry("700x400")

    Label(root, text="Name").grid(row=0, column=0)
    Label(root, text="Category").grid(row=0, column=1)
    Label(root, text="Priority").grid(row=0, column=2)
    Label(root, text="DueDate (YYYY-MM-DD)").grid(row=0, column=3)
    Label(root, text="Status").grid(row=0, column=4)

    name_entry = Entry(root)
    name_entry.grid(row=1, column=0)
    category_entry = Entry(root)
    category_entry.grid(row=1, column=1)
    priority_entry = Entry(root)
    priority_entry.grid(row=1, column=2)
    dueDate_entry = Entry(root)
    dueDate_entry.grid(row=1, column=3)
    status_entry = Entry(root)
    status_entry.grid(row=1, column=4)

    tree = ttk.Treeview(root, columns=("ID","Name","Category","Priority","DueDate","Status"), show='headings')
    for col in tree["columns"]:
        tree.heading(col, text=col)
        tree.column(col, width=100)
    tree.grid(row=2, column=0, columnspan=5)

    def refresh_tree():
        for item in tree.get_children():
            tree.delete(item)
        for row in get_all_tasks():
            tree.insert("", END, values=row)

    refresh_tree()

    def add_task_gui():
        add_task(name_entry.get(), category_entry.get(), priority_entry.get(),
                 dueDate_entry.get(), status_entry.get())
        refresh_tree()
        tree.selection_remove(tree.selection())  # махаме селекцията

    def edit_task_gui():
        selected = tree.selection()
        if not selected:
            return
        task_id = tree.item(selected[0])['values'][0]
        edit_task(task_id, name_entry.get(), category_entry.get(), priority_entry.get(),
                  dueDate_entry.get(), status_entry.get())
        refresh_tree()
        tree.selection_remove(tree.selection())

    def delete_task_gui():
        selected = tree.selection()
        if not selected:
            return
        task_id = tree.item(selected[0])['values'][0]
        delete_task(task_id)
        refresh_tree()
        tree.selection_remove(tree.selection())

    def on_tree_select(event):
        selected = tree.selection()
        if not selected:
            return
        values = tree.item(selected[0])['values']
        name_entry.delete(0, END)
        name_entry.insert(0, values[1])
        category_entry.delete(0, END)
        category_entry.insert(0, values[2])
        priority_entry.delete(0, END)
        priority_entry.insert(0, values[3])
        dueDate_entry.delete(0, END)
        dueDate_entry.insert(0, values[4])
        status_entry.delete(0, END)
        status_entry.insert(0, values[5])

    tree.bind("<<TreeviewSelect>>", on_tree_select)

    Button(root, text="Add Task", command=add_task_gui).grid(row=3, column=0)
    Button(root, text="Edit Task", command=edit_task_gui).grid(row=3, column=1)
    Button(root, text="Delete Task", command=delete_task_gui).grid(row=3, column=2)
    Button(root, text="Refresh", command=refresh_tree).grid(row=3, column=3)
    Button(root, text="Exit", command=root.destroy).grid(row=3, column=4)

    root.mainloop()
