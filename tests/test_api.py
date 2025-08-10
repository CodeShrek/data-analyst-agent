import pytest
from fastapi.testclient import TestClient
from app.main import app
import tempfile
import os
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend for testing

client = TestClient(app)

def test_health_check():
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_missing_questions_file():
    """Test API rejects requests without questions.txt"""
    response = client.post(
        "/api/", 
        files=[("files", ("data.csv", b"test,data\n1,2", "text/csv"))]
    )
    assert response.status_code == 400
    assert "questions.txt file is required" in response.json()["detail"]

def test_questions_file_only():
    """Test API accepts requests with only questions.txt"""
    questions_content = """
    1. How many rows are in the dataset?
    2. What is the average value?
    """
    
    # Use the correct format for file uploads in FastAPI tests
    response = client.post(
        "/api/", 
        files=[("files", ("questions.txt", questions_content.encode(), "text/plain"))]
    )
    
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) == 2

def test_with_data_files():
    """Test API with questions and data files"""
    questions_content = """
    1. How many rows are in the dataset?
    2. What is the correlation between x and y?
    """
    
    csv_content = "x,y\n1,2\n3,4\n5,6"
    
    response = client.post(
        "/api/", 
        files=[
            ("files", ("questions.txt", questions_content.encode(), "text/plain")),
            ("files", ("data.csv", csv_content.encode(), "text/csv"))
        ]
    )
    
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) == 2

def test_visualization_request():
    """Test API handles visualization requests"""
    questions_content = """
    1. Create a scatterplot of x vs y
    """
    
    csv_content = "x,y\n1,2\n3,4\n5,6"
    
    response = client.post(
        "/api/", 
        files=[
            ("files", ("questions.txt", questions_content.encode(), "text/plain")),
            ("files", ("data.csv", csv_content.encode(), "text/csv"))
        ]
    )
    
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) == 1
    
    # Check if response contains base64 image
    answer = response.json()[0]
    assert isinstance(answer, str)
    assert answer.startswith("data:image/png;base64,")

def test_scraping_request():
    """Test API handles scraping requests"""
    questions_content = """
    Scrape the list of highest grossing films from Wikipedia. It is at the URL:
    https://en.wikipedia.org/wiki/List_of_highest-grossing_films
    
    1. How many movies are in the list?
    """
    
    response = client.post(
        "/api/", 
        files=[("files", ("questions.txt", questions_content.encode(), "text/plain"))]
    )
    
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) == 1

def test_response_format():
    """Test API returns correct response format"""
    questions_content = """
    1. Simple question
    2. Another question
    """
    
    response = client.post(
        "/api/", 
        files=[("files", ("questions.txt", questions_content.encode(), "text/plain"))]
    )
    
    assert response.status_code == 200
    result = response.json()
    
    # Should return a list, not a dictionary
    assert isinstance(result, list)
    assert not isinstance(result, dict)
    
    # Should not have "answers" key
    assert "answers" not in result

if __name__ == "__main__":
    pytest.main([__file__])