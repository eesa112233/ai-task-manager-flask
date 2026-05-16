from database import get_connection


def add_task(title, priority, deadline):
    if title is None:
        raise ValueError("Task title is required")

    cleaned_title = title.strip()
    if cleaned_title == "":
        raise ValueError("Task title cannot be empty")

    valid_priorities = {"Low", "Medium", "High"}
    if priority not in valid_priorities:
        raise ValueError("Invalid priority value")

    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO tasks (title, priority, deadline, completed) VALUES (?, ?, ?, ?)",
            (cleaned_title, priority, deadline, 0)
        )
        conn.commit()
    finally:
        conn.close()


def get_all_tasks():
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM tasks ORDER BY id DESC")
        tasks = cursor.fetchall()
        return tasks
    finally:
        conn.close()


def mark_task_complete(task_id):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE tasks SET completed = 1 WHERE id = ?",
            (task_id,)
        )
        conn.commit()
    finally:
        conn.close()


def delete_task(task_id):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "DELETE FROM tasks WHERE id = ?",
            (task_id,)
        )
        conn.commit()
    finally:
        conn.close()


def filter_tasks_by_priority(priority):
    valid_priorities = {"Low", "Medium", "High"}
    if priority not in valid_priorities:
        raise ValueError("Invalid priority value")

    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM tasks WHERE priority = ? ORDER BY id DESC",
            (priority,)
        )
        tasks = cursor.fetchall()
        return tasks
    finally:
        conn.close()