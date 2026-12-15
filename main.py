import json
import uuid


def header():
    print("===== TO-DO APPLICATION =====\n")


header()


def menu():
    print(
        "1. Add Task\n2. View Tasks\n3. Delete Task\n4. Complete Task\n5. Search Task\n6. Exit"
    )


def user_menu_choice():
    user_choice = input("Enter your choice: ").strip()
    return user_choice


def load_tasks():
    try:
        with open("tasks.json", "r") as file:
            content = json.load(file)

            return content
    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("Invalid JSON file!")
        return []


# ADD TASK LOGIC STARTS HERE
task_list = load_tasks()


def add_task_title():
    print("===== ADD TASK =====")


def get_task_name():
    task_name = input("Enter task name: ")
    return task_name


def create_task(task_name):
    random_id = str(uuid.uuid4())
    return {"id": random_id, "task": task_name, "completed": False}


def save_tasks(task_list):
    with open("tasks.json", "w") as file:
        json.dump(task_list, file, indent=4)


def add_task():
    task_name = get_task_name().strip()

    if not task_name:
        print("Please Enter task name")
        return

    new_task = create_task(task_name)

    task_list.append(new_task)

    save_tasks(task_list)

    print("Task added successfully!")


# View task logic


def view_task_title():
    print("===== YOUR TASKS =====\n")


def view_tasks(task_list):
    if not task_list:
        print("No tasks found!")
        return

    for index, task in enumerate(task_list, start=1):
        status = "Completed" if task["completed"] else "Pending"
        print(f"{index} {task['task']} - {status}")
        print(f"   ID: {task['id']}")


# delete task logic


def delete_task_title():
    print("===== DELETE TASK =====\n")


def get_task_id(purpose):
    task_id = input(f"Enter task ID to {purpose} : ").strip()
    return task_id


def delete_task(task_list):

    if not task_list:
        print("No tasks found!")
        return

    view_tasks(task_list)

    task_id = get_task_id("delete")

    for task in task_list:
        if task["id"] == task_id:
            task_list.remove(task)
            save_tasks(task_list)
            print("Task deleted Successfully")
            return

    print("Task not found!")


# complete task logic


def complete_task_title():
    print("===== COMPLETE TASK =====\n")


def complete_task(task_list):
    if not task_list:
        print("No tasks found!")
        return

    view_tasks(task_list)

    task_id = get_task_id("Complete task")

    for task in task_list:
        if task["id"] == task_id:

            task["completed"] = not task["completed"]
            save_tasks(task_list)

            if task["completed"]:
                print("Task completed successfully!")
            else:
                print("Task marked as pending!")

            return

    print("Task not found!")


def search_task_title():
    print("===== SEARCH TASK =====")


def get_search_res():
    search_res = input("Enter task name to search: ").strip().lower()
    return search_res


def search_task(task_list):
    if not task_list:
        print("No tasks found!")
        return

    search_res = get_search_res()

    if not search_res:
        print("Please enter a search keyword!")
        return

    print("Search Results:")

    result = [task for task in task_list if search_res in task["task"].lower()]

    for index, task in enumerate(result, start=1):
        status = "Completed" if task["completed"] else "Pending"
        print(f"{index}. {task['task']} - {status}")

    print(f"\n {len(result)} tasks found!")


while True:
    menu()
    user_choice = user_menu_choice().strip()

    if not user_choice:
        print("Please Enter a choice")
        continue

    if user_choice == "1":
        add_task_title()
        add_task()
    elif user_choice == "2":
        view_task_title()
        view_tasks(task_list)
    elif user_choice == "3":
        delete_task_title()
        delete_task(task_list)
    elif user_choice == "4":
        complete_task_title()
        complete_task(task_list)
    elif user_choice == "5":
        search_task_title()
        search_task(task_list)
    elif user_choice == "6":
        print("Thank you for using To-Do App!")
        break
    else:
        print("Please Enter a correct choice.")
