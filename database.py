import sqlite3

conn = sqlite3.connect("game.db")
cur = conn.cursor()
cur.execute("""CREATE TABLE IF NOT EXISTS users (
        user_id INTEGER PRYMARY KEY,
        level INTEGER DEFAULT 1,
        attempts INTEGER DEFAULT 0,
        wins INTEGER DEFAULT 0
    );
""")

conn.commit()

def add_user_if_not_exists(user_id):
    cur.execute("SELECT user_id FROM users WHERE user_id = ?", (user_id,))
    user = cur.fetchone()
    if user is None:
        cur.execute("INSERT INTO users (user_id) VALUES (?)", (user_id,))
        conn.commit()

def update_level(user_id, level):
    cur.execute("UPDATE users SET level = ? WHERE user_id = ?", (level, user_id))
    conn.commit()

def add_attempts(user_id):
    cur.execute("UPDATE users SET attempts = attempts + 1 WHERE user_id = ?", (user_id,))
    conn.commit()

def add_wins(user_id):
    cur.execute("UPDATE users SET wins = wins + 1 WHERE user_id = ?", (user_id,))
    conn.commit()

def get_stats(user_id):
    cur.execute("SELECT level, attempts, wins FROM users WHERE user_id = ?", (user_id,))
    return cur.fetchone()
