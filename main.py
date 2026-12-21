from connection import *
import asyncio

async def main():
    while True:
        await create_table()
        n = int(input("Enter 1 to add task, \n2 to show all tasks, " \
        "\n3 to show task by id, \n4 to update task, \n5 to delete task, \n0 to exit: "))
        match n:
            case 1:
                print("Adding a new task...")
                title = input("Enter task title: ")
                description = input("Enter task description: ")
                status = await add_task(title, description)
                if status == True:
                    print("Task added successfully!")
                else:
                    print("Failed to add task.")
            case 2:
                print("All tasks...")
                tasks = await get_tasks()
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
                task = await show_task(task_id)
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
                task_id = int(input("Enter task id if you want to skip jusst press Enter: "))
                title = input("Enter new task title: ")
                description = input("Enter new task description: ")
                is_active = input("Is the task active? (yes/no): ").strip().lower() == 'yes'
                status = await update_task(task_id, title, description, is_active)
                if status == True:
                    print("Task updated successfully!")
                else:
                    print("Failed to update task.")
            case 5:
                print("Delete task by id")
                task_id = int(input("Enter task id: "))
                status = await delete_task(task_id)
                if status == True:
                    print("Task deleted successfully!")
                else:
                    print("Failed to delete task.")
            case 0:
                print("Exiting...")
                break

if __name__ == "__main__":
    asyncio.run(main())