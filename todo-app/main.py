import add_task
import view_tasks

while True:
    print("\nTODO APP")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_task.add()
    elif choice == "2":
        view_tasks.view()
    elif choice == "3":
        break
    else:
        print("Invalid choice")