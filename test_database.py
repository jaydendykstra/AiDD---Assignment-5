"""
Test script for database functionality in the Flask website.
This file tests the Database Access Layer (DAL) to ensure database operations work correctly.
"""

import pytest
import sqlite3
import os
import tempfile
from DAL import DatabaseAccessLayer


class TestDatabaseConnection:
    """Test database connection and initialization."""
    
    def test_database_connection(self):
        """Test that database connection can be established."""
        # Create a temporary database for testing
        with tempfile.NamedTemporaryFile(suffix='.db', delete=False) as tmp_db:
            db_path = tmp_db.name
        
        try:
            # Test database connection
            dal = DatabaseAccessLayer(db_path)
            conn = dal.get_connection()
            assert conn is not None
            conn.close()
        finally:
            # Clean up temporary database
            if os.path.exists(db_path):
                os.unlink(db_path)
    
    def test_database_initialization(self):
        """Test that database tables are created properly."""
        with tempfile.NamedTemporaryFile(suffix='.db', delete=False) as tmp_db:
            db_path = tmp_db.name
        
        try:
            dal = DatabaseAccessLayer(db_path)
            
            # Check if projects table exists
            with dal.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='projects'")
                result = cursor.fetchone()
                assert result is not None
                assert result[0] == 'projects'
        finally:
            if os.path.exists(db_path):
                os.unlink(db_path)
    
    def test_database_table_structure(self):
        """Test that the projects table has the correct structure."""
        with tempfile.NamedTemporaryFile(suffix='.db', delete=False) as tmp_db:
            db_path = tmp_db.name
        
        try:
            dal = DatabaseAccessLayer(db_path)
            
            with dal.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("PRAGMA table_info(projects)")
                columns = cursor.fetchall()
                
                # Check that all expected columns exist
                column_names = [col[1] for col in columns]
                expected_columns = ['id', 'title', 'description', 'image_filename', 'created_date', 'updated_date']
                
                for expected_col in expected_columns:
                    assert expected_col in column_names
        finally:
            if os.path.exists(db_path):
                os.unlink(db_path)


class TestDatabaseOperations:
    """Test database CRUD operations."""
    
    def test_add_project(self):
        """Test adding a new project to the database."""
        with tempfile.NamedTemporaryFile(suffix='.db', delete=False) as tmp_db:
            db_path = tmp_db.name
        
        try:
            dal = DatabaseAccessLayer(db_path)
            
            # Add a test project
            project_id = dal.add_project("Test Project", "Test Description", "test.jpg")
            assert project_id is not None
            assert project_id > 0
            
            # Verify project was added
            project = dal.get_project_by_id(project_id)
            assert project is not None
            assert project['title'] == "Test Project"
            assert project['description'] == "Test Description"
            assert project['image_filename'] == "test.jpg"
        finally:
            if os.path.exists(db_path):
                os.unlink(db_path)
    
    def test_get_all_projects(self):
        """Test retrieving all projects from the database."""
        with tempfile.NamedTemporaryFile(suffix='.db', delete=False) as tmp_db:
            db_path = tmp_db.name
        
        try:
            dal = DatabaseAccessLayer(db_path)
            
            # Add multiple test projects
            dal.add_project("Project 1", "Description 1", "image1.jpg")
            dal.add_project("Project 2", "Description 2", "image2.jpg")
            
            # Get all projects
            projects = dal.get_all_projects()
            assert len(projects) == 2
            assert projects[0]['title'] in ["Project 1", "Project 2"]
            assert projects[1]['title'] in ["Project 1", "Project 2"]
        finally:
            if os.path.exists(db_path):
                os.unlink(db_path)
    
    def test_get_project_by_id(self):
        """Test retrieving a specific project by ID."""
        with tempfile.NamedTemporaryFile(suffix='.db', delete=False) as tmp_db:
            db_path = tmp_db.name
        
        try:
            dal = DatabaseAccessLayer(db_path)
            
            # Add a test project
            project_id = dal.add_project("Specific Project", "Specific Description", "specific.jpg")
            
            # Get project by ID
            project = dal.get_project_by_id(project_id)
            assert project is not None
            assert project['title'] == "Specific Project"
            assert project['description'] == "Specific Description"
            
            # Test with non-existent ID
            non_existent = dal.get_project_by_id(999)
            assert non_existent is None
        finally:
            if os.path.exists(db_path):
                os.unlink(db_path)
    
    def test_update_project(self):
        """Test updating an existing project."""
        with tempfile.NamedTemporaryFile(suffix='.db', delete=False) as tmp_db:
            db_path = tmp_db.name
        
        try:
            dal = DatabaseAccessLayer(db_path)
            
            # Add a test project
            project_id = dal.add_project("Original Title", "Original Description", "original.jpg")
            
            # Update the project
            success = dal.update_project(project_id, "Updated Title", "Updated Description", "updated.jpg")
            assert success is True
            
            # Verify the update
            project = dal.get_project_by_id(project_id)
            assert project['title'] == "Updated Title"
            assert project['description'] == "Updated Description"
            assert project['image_filename'] == "updated.jpg"
        finally:
            if os.path.exists(db_path):
                os.unlink(db_path)
    
    def test_delete_project(self):
        """Test deleting a project from the database."""
        with tempfile.NamedTemporaryFile(suffix='.db', delete=False) as tmp_db:
            db_path = tmp_db.name
        
        try:
            dal = DatabaseAccessLayer(db_path)
            
            # Add a test project
            project_id = dal.add_project("To Delete", "Will be deleted", "delete.jpg")
            
            # Verify project exists
            assert dal.project_exists(project_id) is True
            
            # Delete the project
            success = dal.delete_project(project_id)
            assert success is True
            
            # Verify project no longer exists
            assert dal.project_exists(project_id) is False
            project = dal.get_project_by_id(project_id)
            assert project is None
        finally:
            if os.path.exists(db_path):
                os.unlink(db_path)
    
    def test_project_exists(self):
        """Test checking if a project exists."""
        with tempfile.NamedTemporaryFile(suffix='.db', delete=False) as tmp_db:
            db_path = tmp_db.name
        
        try:
            dal = DatabaseAccessLayer(db_path)
            
            # Test with non-existent project
            assert dal.project_exists(999) is False
            
            # Add a project
            project_id = dal.add_project("Exists Test", "Test Description", "exists.jpg")
            
            # Test with existing project
            assert dal.project_exists(project_id) is True
        finally:
            if os.path.exists(db_path):
                os.unlink(db_path)
    
    def test_get_projects_count(self):
        """Test getting the count of projects in the database."""
        with tempfile.NamedTemporaryFile(suffix='.db', delete=False) as tmp_db:
            db_path = tmp_db.name
        
        try:
            dal = DatabaseAccessLayer(db_path)
            
            # Initially should be 0
            assert dal.get_projects_count() == 0
            
            # Add projects and check count
            dal.add_project("Project 1", "Description 1", "img1.jpg")
            assert dal.get_projects_count() == 1
            
            dal.add_project("Project 2", "Description 2", "img2.jpg")
            assert dal.get_projects_count() == 2
        finally:
            if os.path.exists(db_path):
                os.unlink(db_path)


if __name__ == "__main__":
    # Run tests if this file is executed directly
    pytest.main([__file__])
