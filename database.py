import sqlite3
import hashlib

def create_table():
    """
    Creates a hidden file 'users.db' to store our user data.
    Inside, it makes a table called 'users' if it doesn't exist yet.
    """
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    
    # Create the table safely
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            password TEXT NOT NULL
        )
    """)
    
    conn.commit()
    conn.close()

def hash_password(password):
    """
    Security Best Practice: Never store passwords as plain text!
    We turn the password into a scrambled string (hash).
    """
    return hashlib.sha256(password.encode()).hexdigest()

def add_user(username, password):
    """
    Tries to add a new user. Returns True if successful, False if username exists.
    """
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    
    hashed_pw = hash_password(password)
    
    try:
        cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, hashed_pw))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        # This happens if the username already exists (because it's a PRIMARY KEY)
        return False
    finally:
        conn.close()

def check_user(username, password):
    """
    Checks if the username and password match what is in the database.
    """
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    
    hashed_pw = hash_password(password)
    
    cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, hashed_pw))
    result = cursor.fetchone()
    
    conn.close()
    
    if result:
        return True
    else:
        return False
