import pymysql
import hashlib

def get_connection():
    connection = pymysql.connect(
        host="localhost",
        user="root",
        password="meghana2227",
        database="interview_assistant"
    )
    return connection

def register_user(name, email, password):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        hashed = hashlib.md5(password.encode()).hexdigest()
        cursor.execute("INSERT INTO users (name, email, password) VALUES (%s, %s, %s)",
                      (name, email, hashed))
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        return False

def login_user(email, password):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        hashed = hashlib.md5(password.encode()).hexdigest()
        cursor.execute("SELECT * FROM users WHERE email=%s AND password=%s",
                      (email, hashed))
        user = cursor.fetchone()
        conn.close()
        return user
    except Exception as e:
        return None