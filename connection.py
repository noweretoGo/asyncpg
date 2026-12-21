from dotenv import load_dotenv
import asyncpg 
import os 

load_dotenv()


async def connection():
    try:
        con = await asyncpg.connect(
            user = "postgres",
            database = "task_manager2",
            password = os.getenv("PASSWORD_DB"),
            host = "localhost",
            port = 5432            
        )
        return con
    except Exception as error:
        print("Error while connecting to database", error)

async def create_table():
    try:
        con = await connection()
        await con.execute(
            """CREATE TABLE IF NOT EXISTS tasks (
                id SERIAL PRIMARY KEY,
                title VARCHAR(100) NOT NULL,
                description TEXT,
                is_active boolean DEFAULT FALSE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )"""
        )
        return True
    except Exception as error:
        print("Error while creating table", error)
    finally:
        await con.close()

async def add_task(title, description):
    try:
        con = await connection()
        await con.execute(
            """INSERT INTO tasks (title, description) VALUES ($1, $2)""",
            title, description
        )
        return True
    except Exception as error:
        print("Error while adding task", error)
    finally:
        await con.close()

async def get_tasks():
    try:
        con = await connection()
        tasks = await con.fetch(
            """SELECT * FROM tasks"""
        )
        return tasks
    except Exception as error:
        print("Error while fetching tasks", error)
    finally:
        await con.close()

async def show_task(task_id):
    try:
        con = await connection()
        task = await con.fetchrow(
            """SELECT * FROM tasks WHERE id = $1""",
            task_id
        )
        return task
    except Exception as error:
        print("Error while fetching task", error)
    finally:
        await con.close()

async def update_task(task_id, title, description, is_active):
    try:
        con = await connection()
        task = await show_task(task_id)
        if title == "":
            title = task["title"]
        if description == "":
            description = task["description"]
        if is_active == "":
            is_active = task["is_active"]
        await con.execute(
            """
            UPDATE tasks SET title = $1, 
            description = $2, 
            is_active = $3 WHERE id = $4""",
            title, description, is_active, task_id
        )
        return True
    except Exception as error:
        print("Error while updating task", error)
    finally:
        await con.close()

async def delete_task(task_id):
    try:
        con = await connection()
        await con.execute(
            """DELETE FROM tasks WHERE id = $1""",
            task_id
        )
        return True
    except Exception as error:
        print("Error while deleting task", error)





