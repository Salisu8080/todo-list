import json
import os

TASKS_FILE = "tasks.json"

# ---------- Core Data Functions ----------

def load_tasks():
    """Load tasks from a JSON file; return empty list if not found."""
    if not os.path.exists(TASKS_FILE):
        return []
    try:
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("⚠️  Error reading tasks file — starting fresh.")
        return []

def save_tasks(tasks):
    """Save all tasks to the JSON file."""
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

# ---------- Task Management Functions ----------

def add_task(tasks):
    """Add a new task."""
    title = input("📝 Enter task title: ").strip()
    if not title:
        print("❌ Task title cannot be empty.")
        return
    task = {"title": title, "completed": False}
    tasks.append(task)
    save_tasks(tasks)
    print(f"✅ Task '{title}' added successfully!")

def view_tasks(tasks, filter_incomplete=False):
    """Display all tasks with their status."""
    if not tasks:
        print("📭 No tasks found.")
        return

    print("\n==== TO-DO LIST ====")
    for i, task in enumerate(tasks, 1):
        if filter_incomplete and task["completed"]:
            continue
        status = "✅ Completed" if task["completed"] else "❌ Incomplete"
        print(f"{i}. {task['title']} - {status}")
    print("====================\n")

def delete_task(tasks):
    """Delete a task by its number."""
    view_tasks(tasks)
    try:
        num = int(input("🗑 Enter task number to delete: "))
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num - 1)
            save_tasks(tasks)
            print(f"🗑 Task '{removed['title']}' deleted.")
        else:
            print("❌ Invalid task number.")
    except ValueError:
        print("❌ Please enter a valid number.")

def mark_complete(tasks):
    """Mark a task as completed."""
    view_tasks(tasks, filter_incomplete=True)
    try:
        num = int(input("✅ Enter task number to mark as complete: "))
        if 1 <= num <= len(tasks):
            tasks[num - 1]["completed"] = True
            save_tasks(tasks)
            print(f"🎉 Task '{tasks[num - 1]['title']}' marked as complete!")
        else:
            print("❌ Invalid task number.")
    except ValueError:
        print("❌ Please enter a valid number.")

# ---------- Menu System ----------

def menu():
    """Display main menu options."""
    print("""
==============================
📋  TO-DO LIST MANAGER (CLI)
==============================
1. Add New Task
2. View All Tasks
3. View Incomplete Tasks
4. Mark Task as Complete
5. Delete Task
6. Exit
==============================
""")

def main():
    """Main app loop."""
    tasks = load_tasks()
    while True:
        menu()
        choice = input("👉 Enter your choice (1-6): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            view_tasks(tasks, filter_incomplete=True)
        elif choice == "4":
            mark_complete(tasks)
        elif choice == "5":
            delete_task(tasks)
        elif choice == "6":
            print("💾 Saving and exiting... Goodbye!")
            save_tasks(tasks)
            break
        else:
            print("❌ Invalid choice. Please select 1–6.")

# ---------- Entry Point ----------
if __name__ == "__main__":
    main()
