import json
import os

TASK_FILE = "tasks.json"

def load_tasks():
    if os.path.exists(TASK_FILE):
        with open(TASK_FILE, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(TASK_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks yet!\n")
        return
    
    print("\nYour Tasks:")
    for idx, task in enumerate(tasks, start=1):
        status = "✔ Done" if task["completed"] else "⏳ Pending"
        print(f"{idx}. {task['title']} - {status}")
    print()

def main():
    tasks = load_tasks()
    
    while True:
        print("\n==== To-Do App ====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task Completed")
        print("4. Delete Task")
        print("5. Exit")
        
        choice = input("Choose an option: ").strip()
        
        if choice == "1":
            title = input("Enter task: ")
            tasks.append({"title": title, "completed": False})
            save_tasks(tasks)
            print("Task added!")
        
        elif choice == "2":
            show_tasks(tasks)
        
        elif choice == "3":
            show_tasks(tasks)
            num = int(input("Enter task number to complete: ")) - 1
            tasks[num]["completed"] = True
            save_tasks(tasks)
            print("Task marked as completed!")
        
        elif choice == "4":
            show_tasks(tasks)
            num = int(input("Enter task number to delete: ")) - 1
            tasks.pop(num)
            save_tasks(tasks)
            print("Task deleted!")
        
        elif choice == "5":
            print("Done, Exiting!")
            break
        
        else:
            print("Invalid input, try again!")

if __name__ == "__main__":
    main()
