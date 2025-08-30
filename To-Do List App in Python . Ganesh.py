import os
import json

# File where tasks will be saved
TASKS_FILE = "tasks.json"

# Load tasks from file
def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r") as file:
            return json.load(file)
    return []

# Save tasks to file
def save_tasks(tasks):
    with open(TASKS_FILE, "w") as file:
        json.dump(tasks, file, indent=4)

# Display all tasks
def view_tasks(tasks):
    if not tasks:
        print("\n📭 Your to-do list is empty!\n")
    else:
        print("\n📋 Your To-Do List:")
        for i, task in enumerate(tasks, 1):
            status = "✅ Done" if task["done"] else "❌ Not Done"
            print(f"{i}. {task['title']} - {status}")
    print()

# Add a new task
def add_task(tasks):
    title = input("🆕 Enter task title: ").strip()
    if title:
        tasks.append({"title": title, "done": False})
        print("✅ Task added.\n")
    else:
        print("⚠️ Task cannot be empty.\n")

# Mark a task as done
def mark_done(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    try:
        index = int(input("Enter task number to mark as done: "))
        if 1 <= index <= len(tasks):
            tasks[index - 1]["done"] = True
            print("🎉 Task marked as done!\n")
        else:
            print("⚠️ Invalid task number.\n")
    except ValueError:
        print("⚠️ Please enter a valid number.\n")

# Delete a task
def delete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    try:
        index = int(input("Enter task number to delete: "))
        if 1 <= index <= len(tasks):
            deleted = tasks.pop(index - 1)
            print(f"🗑️ Deleted task: '{deleted['title']}'\n")
        else:
            print("⚠️ Invalid task number.\n")
    except ValueError:
        print("⚠️ Please enter a valid number.\n")

# Main app loop
def main():
    tasks = load_tasks()
    while True:
        print("📌 TaskMaster — To-Do List Manager")
        print("----------------------------------")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Mark Task as Done")
        print("4. Delete Task")
        print("5. Exit")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            mark_done(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            save_tasks(tasks)
            print("\n💾 Tasks saved. Goodbye! 👋\n")
            break
        else:
            print("⚠️ Invalid option. Please choose 1 to 5.\n")

if __name__ == "__main__":
    main()
