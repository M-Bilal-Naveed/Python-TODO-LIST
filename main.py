from functions import *

while True:

    print("\n===== TODO APP ====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Complete Task")
    print("5. Remove Task")
    print("6. Exit")

    choice = input("Enter Your Chose: ")

    match choice:

        case '1':
            title = input("Enter the Task: ")
            add_Task(title)

        case '2':
            view_All_Tasks()

        case '3':
            view_All_Tasks()
            task_id = int(input("Enter task Id that you want update: "))
            new_title = input("Enter the new task name: ")
            update_Task(task_id, new_title)

        case '4':
            view_All_Tasks()
            task_id = int(input("Enter task Id that you want update: "))
            complete_Task(task_id)

        case '5':
            view_All_Tasks()
            task_id = int(input("Enter task Id that you want delete: "))
            remove_Task(task_id)

        case '6':
            print("Good Bye")
            break

        case _:
            print("Invalid choice. Please enter a number between 1 and 6.")