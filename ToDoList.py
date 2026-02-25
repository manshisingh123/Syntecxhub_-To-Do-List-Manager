import json
import os

FILE_NAME = "tasks.json"


# ------------------ File Handling ------------------

def load_tasks():
    """Load tasks from JSON file."""
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return []
    return []


def save_tasks(tasks):
    """Save tasks to JSON file."""
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


# ------------------ Task Operations ------------------

def add_task(tasks):
    task_name = input("Enter task name: ").strip()
    if task_name:
        tasks.append({"task": task_name, "status": "Pending"})
        save_tasks(tasks)
        print("✅ Task added successfully.")
    else:
        print("⚠ Task cannot be empty.")


def view_tasks(tasks):
    if not tasks:
        print("📭 No tasks available.")
        return

    print("\n--- Your Tasks ---")
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task['task']} [{task['status']}]")
    print()


def mark_task_done(tasks):
    view_tasks(tasks)
    try:
        task_no = int(input("Enter task number to mark as completed: "))
        if 1 <= task_no <= len(tasks):
            tasks[task_no - 1]["status"] = "Completed"
            save_tasks(tasks)
            print("✅ Task marked as completed.")
        else:
            print("❌ Invalid task number.")
    except ValueError:
        print("⚠ Please enter a valid number.")


def delete_task(tasks):
    view_tasks(tasks)
    try:
        task_no = int(input("Enter task number to delete: "))
        if 1 <= task_no <= len(tasks):
            deleted = tasks.pop(task_no - 1)
            save_tasks(tasks)
            print(f"🗑 Deleted task: {deleted['task']}")
        else:
            print("❌ Invalid task number.")
    except ValueError:
        print("⚠ Please enter a valid number.")


# ------------------ Main Menu ------------------

def show_menu():
    print("\n==== TO-DO LIST MANAGER ====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Exit")


def main():
    tasks = load_tasks()

    while True:
        show_menu()
        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            mark_task_done(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("👋 Exiting To-Do List Manager. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please select 1-5.")


# ------------------ Program Entry ------------------

if __name__ == "__main__":
    main()