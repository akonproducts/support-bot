import sqlite3


# =========================
# Connect DB
# =========================
conn = sqlite3.connect("support.db")
cursor = conn.cursor()


# =========================
# Create tables
# =========================
def create_tables():
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            language TEXT
        )
    """)
    conn.commit()


# =========================
# Save new user
# =========================
def save_user(user_id, language=None):
    cursor.execute("""
        INSERT OR IGNORE INTO users (user_id, language)
        VALUES (?, ?)
    """, (user_id, language))
    conn.commit()


# =========================
# Update language
# =========================
def update_language(user_id, language):
    cursor.execute("""
        UPDATE users
        SET language = ?
        WHERE user_id = ?
    """, (language, user_id))
    conn.commit()


# =========================
# Get language
# =========================
def get_language(user_id):
    cursor.execute("""
        SELECT language FROM users
        WHERE user_id = ?
    """, (user_id,))

    result = cursor.fetchone()

    if result:
        return result[0]

    return None


# =========================
# Get all users
# =========================
def get_all_users():
    cursor.execute("""
        SELECT user_id FROM users
    """)

    return cursor.fetchall()


# =========================
# Users count
# =========================
def get_users_count():
    cursor.execute("""
        SELECT COUNT(*) FROM users
    """)

    return cursor.fetchone()[0]