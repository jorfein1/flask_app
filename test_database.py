import pytest
import sqlite3
import os
from DAL import get_all_projects

def test_database_connection():
    assert os.path.exists('projects.db'), "Database file does not exist."
    conn = sqlite3.connect('projects.db')
    try:
        cursor = conn.cursor()
        cursor.execute('SELECT 1')
    finally:
        conn.close()

def test_get_all_projects():
    projects = get_all_projects()
    assert isinstance(projects, list)
