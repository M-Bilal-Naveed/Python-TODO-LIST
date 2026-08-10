import json
import os

FILE_NAME = "tasks.json"

def load_Tasks():

    if not os.path.exists(FILE_NAME):
        return []
    
    else:
        with open(FILE_NAME, 'r') as file:
            return json.load(file)

def save_Tasks(tasks):
        with open(FILE_NAME, "w") as file:
            json.dump(tasks, file, indent=4)

# ADD TASK
def add_Task(title):

    tasks = load_Tasks()

    task ={
        "id": len(tasks)+1,
        "title": title,
        "completed": False
    }

    tasks.append(task)
    save_Tasks(tasks)

# Remove Task

def remove_Task(task_id):

    tasks = load_Tasks()

    tasks = [task for task in tasks if task["id"] != task_id]

    for index, task in enumerate(tasks, start=1):
        task['id'] = index

    save_Tasks(tasks)

# View All Tasks

def view_All_Tasks():

    tasks =load_Tasks()

    if not tasks:
        print("\nNo Task Found\n")
        return

    print("\nTodo List")
    print("*"* 20)

    for task in tasks:
        status = "✓" if task["completed"] else "✗"
        print(f'{task["id"]}. {task["title"]} [{status}]')

# Update Task
def update_Task(task_id, new_title):
    tasks = load_Tasks()

    for task in tasks:
        if task['id'] == task_id:
            task['title'] = new_title
            break

    save_Tasks(tasks)

# Complete task
def complete_Task(task_id):

    tasks = load_Tasks()
    
    for task in tasks:
        if task['id'] == task_id:
            task['completed'] = True
            break
    
    save_Tasks(tasks)
