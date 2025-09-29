import sqlite3

DB_PATH = "farm.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS users (
                    user_id INTEGER PRIMARY KEY,
                    name TEXT,
                    coins INTEGER DEFAULT 100
                )""")
    c.execute("""CREATE TABLE IF NOT EXISTS inventory (
                    user_id INTEGER,
                    item TEXT,
                    qty INTEGER,
                    PRIMARY KEY(user_id, item)
                )""")
    conn.commit()
    conn.close()

def add_user(user_id, name):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("INSERT OR IGNORE INTO users (user_id, name) VALUES (?, ?)", (user_id, name))
    conn.commit()
    conn.close()

def get_inventory(user_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT item, qty FROM inventory WHERE user_id=?", (user_id,))
    rows = c.fetchall()
    conn.close()
    return {item: qty for item, qty in rows} if rows else {}
