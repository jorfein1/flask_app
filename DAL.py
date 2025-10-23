import sqlite3
import os

DB_FILENAME = os.path.join(os.path.dirname(__file__), 'projects.db')

def get_connection():
    conn = sqlite3.connect(DB_FILENAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            image_file_name TEXT
        )
    ''')
    conn.commit()
    conn.close()

def get_all_projects():
    conn = get_connection()
    c = conn.cursor()
    c.execute('SELECT id, title, description, image_file_name FROM projects ORDER BY id DESC')
    rows = c.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def add_project(title, description, image_file_name):
    conn = get_connection()
    c = conn.cursor()
    c.execute('INSERT INTO projects (title, description, image_file_name) VALUES (?, ?, ?)',
              (title, description, image_file_name))
    conn.commit()
    conn.close()

def delete_project(project_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute('DELETE FROM projects WHERE id = ?', (project_id,))
    conn.commit()
    conn.close()
