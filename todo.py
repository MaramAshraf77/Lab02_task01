tasks = []

def add_task(task):
    """Add a new task to the list"""
    tasks.append({"title": task, "completed": False})
    print(f'✅ Task added: "{task}"')

def list_tasks():
    """List all tasks with their status"""
    if not tasks:
        print("🟡 No tasks yet!")
        return
    print("\nYour To-Do List:")
    for i, t in enumerate(tasks, start=1):
        status = "✅ Done" if t["completed"] else "❌ Not done"
        print(f"{i}. {t['title']} - {status}")
    print()





# 🧠 Simple CLI menu
def main():
    while True:
        print("\n=== To-Do List ===")
        print("1. Add task")
        print("2. List tasks")
        print("3. Remove task")
        print("4. Mark complete")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            task = input("Enter new task: ")
            add_task(task)
        elif choice == "2":
            list_tasks()
        elif choice == "5":
            print("👋 Goodbye!")
            break
        else:
            print("⚠️ Invalid choice!")

if __name__ == "__main__":
    main()
