from connection import *
import asyncio


async def login_menu():
    while True:
        n = int(input("Enter 1 to login, \n2 to register, \n0 to exit: "))
        match n:
            case 1:
                print("Entering login sequence!")
                username = input("Enter your username: ")
                password = input("Enter your password: ")
                user = await login_user(username, password)
                if user:
                    print(f"Welcome {username}!")
                    return user
                else:
                    print("No such user or incorrect password!")
            case 2:
                print("Entering registration sequence!")
                username = input("Enter your username: ").strip()
                if len(username) < 3:
                    print("Username must be 3 charachters at least!")
                    continue
                password = input("Enter your password: ")
                if len(password) < 6:
                    print("Password must be at least 6 characters.")
                    continue
                if password != input("Repeat password: "):
                    print("Password do not match")
                    continue
                if await registered_user(username, password):
                    print("Registration successfull! You can login now")
                else: 
                    print("Failed to register!")
            case 0:
                break
            case _:
                print("Wrong option")
                



async def main():
    await create_table()
    user = await login_menu()
    if user is None:
        print("Exiting...")
        return
    user_id = user["id"]

    while True:
        n = int(input("Enter 1 to add task, \n2 to show all tasks, " \
        "\n3 to show task by id, \n4 to update task, \n5 to delete task, \n0 to exit: "))
        match n:
            case 1:
                print("Adding a new task...")
                title = input("Enter task title: ")
                description = input("Enter task description: ")
                status = await add_task(user_id, title, description)
                if status == True:
                    print("Task added successfully!")
                else:
                    print("Failed to add task.")
            case 2:
                print("All tasks...")
                tasks = await get_tasks(user_id)
                for task in tasks:
                    print(f"""
ID: {task["id"]}
Title: {task["title"]}
Description: {task["description"]}
Is Active: {task["is_active"]}
Created At: {task["created_at"]}                           
                        """)
            case 3:
                print("Show task by id")
                task_id = int(input("Enter task id: "))
                task = await show_task(user_id, task_id)
                if task:
                    print(f"""
ID: {task["id"]}
Title: {task["title"]}
Description: {task["description"]}
Is Active: {task["is_active"]}
Created At: {task["created_at"]}                           
                        """)
                else:
                    print("Task not found.")
            case 4:
                print("Update task by id")
                task_id = int(input("Enter task id: "))
                title = input("Enter new task title (Enter to skip): ")
                description = input("Enter new task description (Enter to skip): ")
                active = input("Is the task active? (yes/no, Enter to skip): ").strip().lower()
                is_active = {"yes": True, "no": False}.get(active)
                status = await update_task(user_id, task_id, title, description, is_active)
                if status == True:
                    print("Task updated successfully!")
                else:
                    print("Failed to update task.")
            case 5:
                print("Delete task by id")
                task_id = int(input("Enter task id: "))
                status = await delete_task(user_id, task_id)
                if status == True:
                    print("Task deleted successfully!")
                else:
                    print("Failed to delete task.")
            case 0:
                print("Exiting...")
                break

if __name__ == "__main__":
    asyncio.run(main())
