import sqlite3

con = sqlite3.connect('tasktracker.db')
cursor = con.cursor()

def init_db():
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            priority TEXT NOT NULL,
            dueDate DATETIME NOT NULL,
            status TEXT NOT NULL
        )
    """)
    con.commit()

def add_task(name, category, priority, dueDate, status):
    cursor.execute("INSERT INTO tasks (name, category, priority, dueDate, status) VALUES (?,?,?,?,?)",
                   (name, category, priority, dueDate, status))
    con.commit()

def edit_task(task_id, name, category, priority, dueDate, status):
    cursor.execute("""
        UPDATE tasks
        SET name=?, category=?, priority=?, dueDate=?, status=?
        WHERE id=?
    """, (name, category, priority, dueDate, status, task_id))
    con.commit()

def delete_task(task_id):
    cursor.execute("DELETE FROM tasks WHERE id=?", (task_id,))
    con.commit()

def get_all_tasks():
    cursor.execute("SELECT * FROM tasks")
    return cursor.fetchall()