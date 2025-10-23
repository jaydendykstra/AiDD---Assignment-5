import sqlite3
import os
from datetime import datetime

class DatabaseAccessLayer:
    def __init__(self, db_name='projects.db'):
        """Initialize the database connection and create tables if they don't exist."""
        self.db_name = db_name
        self.init_database()
    
    def get_connection(self):
        """Get a database connection."""
        return sqlite3.connect(self.db_name)
    
    def init_database(self):
        """Initialize the database and create tables if they don't exist."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            # Create projects table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS projects (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    description TEXT NOT NULL,
                    image_filename TEXT NOT NULL,
                    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            conn.commit()
    
    def get_all_projects(self):
        """Retrieve all projects from the database."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM projects ORDER BY created_date DESC')
            columns = [description[0] for description in cursor.description]
            projects = []
            for row in cursor.fetchall():
                project = dict(zip(columns, row))
                projects.append(project)
            return projects
    
    def get_project_by_id(self, project_id):
        """Retrieve a specific project by its ID."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM projects WHERE id = ?', (project_id,))
            columns = [description[0] for description in cursor.description]
            row = cursor.fetchone()
            if row:
                return dict(zip(columns, row))
            return None
    
    def add_project(self, title, description, image_filename):
        """Add a new project to the database."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO projects (title, description, image_filename)
                VALUES (?, ?, ?)
            ''', (title, description, image_filename))
            conn.commit()
            return cursor.lastrowid
    
    def update_project(self, project_id, title, description, image_filename):
        """Update an existing project in the database."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE projects 
                SET title = ?, description = ?, image_filename = ?, updated_date = CURRENT_TIMESTAMP
                WHERE id = ?
            ''', (title, description, image_filename, project_id))
            conn.commit()
            return cursor.rowcount > 0
    
    def delete_project(self, project_id):
        """Delete a project from the database."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM projects WHERE id = ?', (project_id,))
            conn.commit()
            return cursor.rowcount > 0
    
    def project_exists(self, project_id):
        """Check if a project exists by its ID."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT COUNT(*) FROM projects WHERE id = ?', (project_id,))
            return cursor.fetchone()[0] > 0
    
    def get_projects_count(self):
        """Get the total number of projects in the database."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT COUNT(*) FROM projects')
            return cursor.fetchone()[0]

# Create a global instance of the DAL
dal = DatabaseAccessLayer()
