import add_task

def view():
    if len(add_task.tasks) == 0:
        print("No tasks")
    else:
        print("Tasks:")
        for t in add_task.tasks:
            print("-", t)