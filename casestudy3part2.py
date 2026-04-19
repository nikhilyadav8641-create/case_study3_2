import os

FILENAME = "tasks.txt"


def initialize_file():
    if not os.path.exists(FILENAME):
        with open(FILENAME, "w") as file:
            pass


def add_task():
    task_id = input("Enter Task ID: ")
    description = input("Enter Task Description: ")
    status = input("Enter Status (Pending/Completed): ")

    with open(FILENAME, "a") as file:
        file.write(task_id + "|" + description + "|" + status + "\n")

    print("Task added successfully.\n")


def view_tasks():
    with open(FILENAME, "r") as file:
        tasks = file.readlines()

    if not tasks:
        print("No tasks found.\n")
        return

    print("\n--- Task List ---")
    for task in tasks:
        task = task.strip()
        if task:
            task_id, description, status = task.split("|")
            print("Task ID     :", task_id)
            print("Description :", description)
            print("Status      :", status)
            print("---------------------------")
    print()


def update_task():
    task_id = input("Enter Task ID to update: ")
    found = False

    with open(FILENAME, "r") as file:
        tasks = file.readlines()

    with open(FILENAME, "w") as file:
        for task in tasks:
            old_id, description, status = task.strip().split("|")

            if old_id == task_id:
                found = True
                print("1. Update Description")
                print("2. Update Status")
                choice = input("Enter your choice: ")

                if choice == "1":
                    description = input("Enter new description: ")
                elif choice == "2":
                    status = input("Enter new status (Pending/Completed): ")
                else:
                    print("Invalid choice. No changes made.")

                file.write(old_id + "|" + description + "|" + status + "\n")
            else:
                file.write(task)

    if found:
        print("Task updated successfully.\n")
    else:
        print("Task ID not found.\n")


def delete_task():
    task_id = input("Enter Task ID to delete: ")
    found = False

    with open(FILENAME, "r") as file:
        tasks = file.readlines()

    with open(FILENAME, "w") as file:
        for task in tasks:
            old_id, description, status = task.strip().split("|")

            if old_id == task_id:
                found = True
            else:
                file.write(task)

    if found:
        print("Task deleted successfully.\n")
    else:
        print("Task ID not found.\n")


def search_task():
    keyword = input("Enter Task ID or keyword to search: ")
    found = False

    with open(FILENAME, "r") as file:
        tasks = file.readlines()

    print("\n--- Search Results ---")
    for task in tasks:
        task = task.strip()
        if task:
            task_id, description, status = task.split("|")
            if keyword.lower() in task_id.lower() or keyword.lower() in description.lower():
                found = True
                print("Task ID     :", task_id)
                print("Description :", description)
                print("Status      :", status)
                print("---------------------------")

    if not found:
        print("No matching task found.")
    print()


def menu():
    initialize_file()

    while True:
        print("===== To-Do Notes Builder =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Search Task")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            update_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            search_task()
        elif choice == "6":
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Please try again.\n")


menu()