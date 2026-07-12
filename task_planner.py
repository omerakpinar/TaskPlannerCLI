import json
import os
from datetime import datetime

DATA_FILE = "tasks.json"
tasks = []


def load_tasks():
    global tasks

    if not os.path.exists(DATA_FILE):
        tasks = []
        return

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            tasks = json.load(file)
    except json.JSONDecodeError:
        print("Task file could not be read. Starting with an empty list.")
        tasks = []


def save_tasks():
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)


def show_menu():
    print("\nTASK PLANNER")
    print("====================")
    print("1 - Add task")
    print("2 - List all tasks")
    print("3 - List pending tasks")
    print("4 - Search task")
    print("5 - Mark task as completed")
    print("6 - Edit task")
    print("7 - Delete task")
    print("8 - Show task summary")
    print("0 - Exit")
    print("====================")


def get_next_id():
    if len(tasks) == 0:
        return 1

    max_id = 0
    for task in tasks:
        if task["id"] > max_id:
            max_id = task["id"]

    return max_id + 1


def read_date(message):
    while True:
        value = input(message).strip()

        if value == "":
            return "No date"

        try:
            datetime.strptime(value, "%Y-%m-%d")
            return value
        except ValueError:
            print("Please use YYYY-MM-DD format or leave it empty.")


def add_task():
    print("\nADD TASK")
    title = input("Title: ").strip()

    while title == "":
        title = input("Title cannot be empty: ").strip()

    category = input("Category: ").strip()

    if category == "":
        category = "General"

    priority = input("Priority (Low/Medium/High): ").strip().title()

    if priority not in ["Low", "Medium", "High"]:
        priority = "Medium"

    due_date = read_date("Due date (YYYY-MM-DD, optional): ")

    task = {
        "id": get_next_id(),
        "title": title,
        "category": category,
        "priority": priority,
        "due_date": due_date,
        "completed": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
    }

    tasks.append(task)
    save_tasks()
    print("Task added.")


def print_task(task):
    status = "Completed" if task["completed"] else "Pending"
    print(f"ID: {task['id']}")
    print(f"Title: {task['title']}")
    print(f"Category: {task['category']}")
    print(f"Priority: {task['priority']}")
    print(f"Due date: {task['due_date']}")
    print(f"Status: {status}")
    print(f"Created at: {task['created_at']}")
    print("------------------------")


def list_tasks(show_only_pending=False):
    found = False

    print("\nTASK LIST")
    for task in tasks:
        if show_only_pending and task["completed"]:
            continue

        print_task(task)
        found = True

    if not found:
        print("No task found.")


def search_task():
    keyword = input("Search keyword: ").strip().lower()
    found = False

    for task in tasks:
        title_match = keyword in task["title"].lower()
        category_match = keyword in task["category"].lower()

        if title_match or category_match:
            print_task(task)
            found = True

    if not found:
        print("No matching task found.")


def find_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task

    return None


def read_task_id():
    try:
        return int(input("Task ID: "))
    except ValueError:
        return -1


def complete_task():
    list_tasks(show_only_pending=True)
    task = find_task(read_task_id())

    if task is None:
        print("Task not found.")
        return

    task["completed"] = True
    save_tasks()
    print("Task marked as completed.")


def edit_task():
    list_tasks()
    task = find_task(read_task_id())

    if task is None:
        print("Task not found.")
        return

    print("Leave empty to keep the current value.")

    title = input(f"New title ({task['title']}): ").strip()
    if title != "":
        task["title"] = title

    category = input(f"New category ({task['category']}): ").strip()
    if category != "":
        task["category"] = category

    priority = input(f"New priority ({task['priority']}): ").strip().title()
    if priority in ["Low", "Medium", "High"]:
        task["priority"] = priority

    due_date = input(f"New due date ({task['due_date']}): ").strip()
    if due_date != "":
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
            task["due_date"] = due_date
        except ValueError:
            print("Invalid date. Old date was kept.")

    save_tasks()
    print("Task updated.")


def delete_task():
    list_tasks()
    task = find_task(read_task_id())

    if task is None:
        print("Task not found.")
        return

    answer = input(f"Delete '{task['title']}'? (y/n): ").strip().lower()

    if answer == "y":
        tasks.remove(task)
        save_tasks()
        print("Task deleted.")
    else:
        print("Delete cancelled.")


def show_summary():
    total = len(tasks)
    completed = 0
    high_priority = 0

    for task in tasks:
        if task["completed"]:
            completed += 1
        if task["priority"] == "High":
            high_priority += 1

    pending = total - completed

    print("\nTASK SUMMARY")
    print(f"Total tasks: {total}")
    print(f"Completed tasks: {completed}")
    print(f"Pending tasks: {pending}")
    print(f"High priority tasks: {high_priority}")


def main():
    load_tasks()

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_task()
        elif choice == "2":
            list_tasks()
        elif choice == "3":
            list_tasks(show_only_pending=True)
        elif choice == "4":
            search_task()
        elif choice == "5":
            complete_task()
        elif choice == "6":
            edit_task()
        elif choice == "7":
            delete_task()
        elif choice == "8":
            show_summary()
        elif choice == "0":
            save_tasks()
            print("Program closed.")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
