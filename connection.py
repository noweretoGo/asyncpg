from dotenv import load_dotenv
import asyncpg 
import os 

load_dotenv()


async def connection():
    try:
        con = await asyncpg.connect(
            user = "postgres",
            database = "task_manager2login",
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
            """
            create table if not exists users (
	        id serial primary key,
	        username varchar(50) not null unique,
	        password varchar(100) not null,
	        created_at timestamp default current_timestamp
            )
            """
        )

        await con.execute(
            """CREATE TABLE IF NOT EXISTS tasks (
                id SERIAL PRIMARY KEY,
                title VARCHAR(100) NOT NULL,
                description TEXT,
                is_active boolean DEFAULT FALSE,
                created_at timestamp default current_timestamp
            )"""
        )

        await con.execute(
            """
            alter table tasks add column if not exists user_id int
            references users(id) on delete cascade
            """
        )

        
        
        return True
    except Exception as error:
        print("Error while creating table", error)
    finally:
        await con.close()

async def registered_user(username, password):
    try:
        con = await connection()
        await con.execute(
            """INSERT into users (username, password) values ($1, $2)""",
            username, password
        )
        return True
    except asyncpg.UniqueViolationError:
        print("Пользователь с таким именем уже существует")
        return False
    except Exception as error:
        print("Error while registering user", error) 
        return False
    finally:
        await con.close()

async def login_user(username, password):
    con = await connection()
    if con is None:
        return None
    try:
        user = await con.fetchrow(
            """SELECT id, username, password FROM users WHERE username = $1""",
            username
        )
        if user and user["password"] == password:
            return user
        return None
    except Exception as error:
        print("Error while logging in", error)
        return None
    finally:
        await con.close()

async def add_task(user_id, title, description):
    try:
        con = await connection()
        await con.execute(
            """INSERT INTO tasks (title, description, user_id) VALUES ($1, $2, $3)""",
            title, description, user_id
        )
        return True
    except Exception as error:
        print("Error while adding task", error)
    finally:
        await con.close()

async def get_tasks(user_id):
    try:
        con = await connection()
        tasks = await con.fetch(
            """SELECT * FROM tasks where user_id = $1 order by id""", user_id
        )
        return tasks
    except Exception as error:
        print("Error while fetching tasks", error)
    finally:
        await con.close()

async def show_task(user_id, task_id):
    try:
        con = await connection()
        task = await con.fetchrow(
            """SELECT * FROM tasks WHERE id = $1 AND user_id = $2""",
            task_id, user_id
        )
        return task
    except Exception as error:
        print("Error while fetching task", error)
    finally:
        await con.close()

async def update_task(user_id, task_id, title, description, is_active):
    try:
        con = await connection()
        task = await show_task(user_id, task_id)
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
            is_active = $3 WHERE id = $4 AND user_id = $5""",
            title, description, is_active, task_id, user_id
        )
        return True
    except Exception as error:
        print("Error while updating task", error)
    finally:
        await con.close()

async def delete_task(user_id, task_id):
    try:
        con = await connection()
        await con.execute(
            """DELETE FROM tasks WHERE id = $1 AND user_id = $2""",
            task_id, user_id
        )
        return True
    except Exception as error:
        print("Error while deleting task", error)
    finally:
            await con.close()





