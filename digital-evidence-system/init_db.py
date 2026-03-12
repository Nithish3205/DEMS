import sqlite3
import hashlib

conn = sqlite3.connect("dems.db")

# users table
conn.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL,
    role TEXT DEFAULT 'user'
)
""")

# evidence table
conn.execute("""
CREATE TABLE IF NOT EXISTS evidence (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    case_id TEXT NOT NULL,
    name TEXT NOT NULL,
    description TEXT,
    filename TEXT NOT NULL,
    hash TEXT NOT NULL,
    status TEXT DEFAULT 'pending',
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

# create admin and user accounts
admin_pass = hashlib.sha256("admin123".encode()).hexdigest()
user_pass = hashlib.sha256("user123".encode()).hexdigest()

conn.execute("INSERT OR IGNORE INTO users (username, password, role) VALUES (?, ?, ?)", ("admin", admin_pass, "admin"))
conn.execute("INSERT OR IGNORE INTO users (username, password, role) VALUES (?, ?, ?)", ("user", user_pass, "user"))

conn.commit()
conn.close()