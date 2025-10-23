"""
Test script for projects functionality in the Flask website.
This file tests the projects page and related functionality.
"""

import pytest
import tempfile
import os
from flask import Flask
from app import app
from DAL import DatabaseAccessLayer


class TestProjectsPage:
    """Test the projects page functionality."""
    
    def test_projects_route_exists(self):
        """Test that the projects route is accessible."""
        with app.test_client() as client:
            response = client.get('/projects')
            assert response.status_code == 200
    
    def test_projects_page_content(self):
        """Test that the projects page contains expected content."""
        with app.test_client() as client:
            response = client.get('/projects')
            assert response.status_code == 200
            
            # Check that the response contains HTML content
            content = response.get_data(as_text=True)
            assert '<html' in content.lower()
            assert 'projects' in content.lower()
    
    def test_projects_with_database(self):
        """Test projects page with database integration."""
        # Create a temporary database for testing
        with tempfile.NamedTemporaryFile(suffix='.db', delete=False) as tmp_db:
            db_path = tmp_db.name
        
        try:
            # Create a test DAL with temporary database
            test_dal = DatabaseAccessLayer(db_path)
            
            # Add some test projects
            test_dal.add_project("Test Project 1", "Description 1", "test1.jpg")
            test_dal.add_project("Test Project 2", "Description 2", "test2.jpg")
            
            # Test that projects are retrieved correctly
            projects = test_dal.get_all_projects()
            assert len(projects) == 2
            assert projects[0]['title'] in ["Test Project 1", "Test Project 2"]
            assert projects[1]['title'] in ["Test Project 1", "Test Project 2"]
        finally:
            if os.path.exists(db_path):
                os.unlink(db_path)


class TestAddProject:
    """Test the add project functionality."""
    
    def test_add_project_route_exists(self):
        """Test that the add project route is accessible."""
        with app.test_client() as client:
            response = client.get('/add_project')
            assert response.status_code == 200
    
    def test_add_project_form_content(self):
        """Test that the add project page contains a form."""
        with app.test_client() as client:
            response = client.get('/add_project')
            assert response.status_code == 200
            
            content = response.get_data(as_text=True)
            assert 'form' in content.lower()
            assert 'title' in content.lower()
            assert 'description' in content.lower()
    
    def test_add_project_post_valid_data(self):
        """Test adding a project with valid data."""
        with app.test_client() as client:
            response = client.post('/add_project', data={
                'title': 'New Test Project',
                'description': 'Test project description',
                'image_filename': 'test_image.jpg'
            }, follow_redirects=True)
            
            # Should redirect to projects page after successful addition
            assert response.status_code == 200
            assert '/projects' in response.request.url or 'projects' in response.get_data(as_text=True)
    
    def test_add_project_post_invalid_data(self):
        """Test adding a project with invalid data."""
        with app.test_client() as client:
            # Test with missing required fields
            response = client.post('/add_project', data={
                'title': '',  # Empty title
                'description': 'Test description',
                'image_filename': 'test.jpg'
            })
            
            # Should return to add_project page with error
            assert response.status_code == 200
            content = response.get_data(as_text=True)
            assert 'error' in content.lower() or 'required' in content.lower()


class TestDeleteProject:
    """Test the delete project functionality."""
    
    def test_delete_project_route_exists(self):
        """Test that the delete project route is accessible."""
        with app.test_client() as client:
            # Test with a non-existent project ID
            response = client.get('/delete_project/999')
            # Should redirect to projects page
            assert response.status_code in [200, 302]


class TestProjectDatabaseIntegration:
    """Test the integration between projects functionality and database."""
    
    def test_database_connection_in_projects(self):
        """Test that projects page can connect to database."""
        with app.test_client() as client:
            response = client.get('/projects')
            assert response.status_code == 200
            
            # If there's a database error, it would show in the response
            content = response.get_data(as_text=True)
            assert 'error' not in content.lower() or 'database' not in content.lower()
    
    def test_projects_data_structure(self):
        """Test that projects data has the expected structure."""
        with tempfile.NamedTemporaryFile(suffix='.db', delete=False) as tmp_db:
            db_path = tmp_db.name
        
        try:
            test_dal = DatabaseAccessLayer(db_path)
            
            # Add a test project
            project_id = test_dal.add_project("Structure Test", "Test Description", "structure.jpg")
            project = test_dal.get_project_by_id(project_id)
            
            # Check that project has all required fields
            required_fields = ['id', 'title', 'description', 'image_filename', 'created_date', 'updated_date']
            for field in required_fields:
                assert field in project
                assert project[field] is not None
        finally:
            if os.path.exists(db_path):
                os.unlink(db_path)


class TestProjectValidation:
    """Test project data validation."""
    
    def test_project_title_validation(self):
        """Test that project titles are handled correctly."""
        with tempfile.NamedTemporaryFile(suffix='.db', delete=False) as tmp_db:
            db_path = tmp_db.name
        
        try:
            test_dal = DatabaseAccessLayer(db_path)
            
            # Test with various title lengths
            short_title = "A"
            long_title = "A" * 100
            
            # Both should be accepted by the database
            id1 = test_dal.add_project(short_title, "Description", "img.jpg")
            id2 = test_dal.add_project(long_title, "Description", "img.jpg")
            
            assert id1 is not None
            assert id2 is not None
            
            # Verify they were stored correctly
            project1 = test_dal.get_project_by_id(id1)
            project2 = test_dal.get_project_by_id(id2)
            
            assert project1['title'] == short_title
            assert project2['title'] == long_title
        finally:
            if os.path.exists(db_path):
                os.unlink(db_path)
    
    def test_project_description_validation(self):
        """Test that project descriptions are handled correctly."""
        with tempfile.NamedTemporaryFile(suffix='.db', delete=False) as tmp_db:
            db_path = tmp_db.name
        
        try:
            test_dal = DatabaseAccessLayer(db_path)
            
            # Test with various description lengths
            short_desc = "Short"
            long_desc = "This is a very long description that contains multiple sentences and should be handled properly by the database system."
            
            id1 = test_dal.add_project("Title 1", short_desc, "img.jpg")
            id2 = test_dal.add_project("Title 2", long_desc, "img.jpg")
            
            assert id1 is not None
            assert id2 is not None
            
            # Verify they were stored correctly
            project1 = test_dal.get_project_by_id(id1)
            project2 = test_dal.get_project_by_id(id2)
            
            assert project1['description'] == short_desc
            assert project2['description'] == long_desc
        finally:
            if os.path.exists(db_path):
                os.unlink(db_path)


if __name__ == "__main__":
    # Run tests if this file is executed directly
    pytest.main([__file__])
