import sqlite3
import pandas as pd

DB = "todo.db"

def init(db_name = DB ):
    with sqlite3.connect(db_name) as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY, name TEXT, status TEXT, date TEXT, user TEXT, note TEXT
        )
        """)
    conn.close()


def add_tk(name, status, date, user, note,db_name = DB):
    with sqlite3.connect(DB) as conn:
        conn.execute("INSERT INTO tasks (name, status, date, user, note) VALUES (?,?,?,?,?)", (name, status, str(date), user, note))
    conn.close()


def get_tk():
    with sqlite3.connect(db_name) as conn:
        return pd.read_sql('SELECT * FROM tasks', conn)
    conn.close()
