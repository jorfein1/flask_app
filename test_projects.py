import pytest
from app import app

# Test the /projects page loads and contains expected content

def test_projects_page():
    tester = app.test_client()
    response = tester.get('/projects')
    assert response.status_code == 200
    assert b"Project" in response.data or b"No projects" in response.data
