import json

def load_tasks():
    try:
        with open("tasks.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_tasks():
    with open("tasks.json", "w") as f:
        json.dump(my_tasks, f)

my_tasks = load_tasks()

def add_task():
    task = input("Enter your task: ")
    my_tasks.append(task)
    save_tasks()
    print("Task added and saved!")

def show_tasks():
    if len(my_tasks) == 0:
        print("No tasks added yet.")
    else:
        print("\n--- Your Tasks ---")
        for i, task in enumerate(my_tasks, 1):
            print(f"{i}. {task}")

def main():
    while True:
        print("\n1. Add Task")
        print("2. View Tasks")
        print("3. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            show_tasks()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()