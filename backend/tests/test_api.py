from fastapi.testclient import TestClient
from app.main import app

# Test client for calling FastAPI routes
client = TestClient(app)


def test_root_route():
    # Check the root endpoint works
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to GradScout API!"}


def test_list_jobs_initially_empty():
    # No jobs should exist at the start
    response = client.get("/jobs")
    assert response.status_code == 200
    assert response.json() == []


def test_create_job():
    # Data sent to the API to create a job
    job_data = {
        "title": "Graduate Software Engineer",
        "company": "Example Ltd",
        "location": "London",
        "source": "Job Board",
        "url": "https://example.com",
        "posted_at": "2026-01-15T09:30:00Z"
    }

    # Create a new job
    response = client.post("/jobs", json=job_data)
    assert response.status_code == 200

    # Check the returned job data
    json_data = response.json()
    assert "id" in json_data
    assert json_data["title"] == job_data["title"]


def test_list_jobs_after_create():
    # Job list should now contain one job
    response = client.get("/jobs")
    assert response.status_code == 200

    jobs = response.json()
    assert len(jobs) == 1
    assert jobs[0]["title"] == "Graduate Software Engineer"
