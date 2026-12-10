import os
import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "127.0.0.1"),
        user=os.getenv("DB_USER", "project_user"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME", "academic_intervention"),
        port=int(os.getenv("DB_PORT", "3306"))
    )