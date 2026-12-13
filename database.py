"""Demo database (in-memory SQLite) - no setup needed."""
import sqlite3

conn = sqlite3.connect(":memory:", check_same_thread=False)


def init_db():
    conn.execute("CREATE TABLE IF NOT EXISTS users (username TEXT, password TEXT)")
    conn.execute("DELETE FROM users")
    conn.executemany(
        "INSERT INTO users VALUES (?, ?)",
        [("admin", "admin123"), ("ali", "ali@123"), ("sara", "sara@456")],
    )
    conn.commit()


init_db()
