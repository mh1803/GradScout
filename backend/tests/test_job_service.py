import sys
from pathlib import Path
from uuid import uuid4
from datetime import datetime, timezone

# Make sure Python can find the app package
sys.path.append(str(Path(__file__).resolve().parent.parent))

from app.core.models import Job
from app.core.job_service import JobService

def test_add_job():
    # Create the service
    service = JobService()
    
    # Create a Job object
    job = Job(
        id=uuid4(),
        title="Graduate Software Engineer",
        company="Example Ltd",
        location="London",
        source="Job Board",
        url="https://example.com",
        posted_at=datetime.now(timezone.utc),
        score=0.0
    )
    
    # Add the job to the service
    service.add_job(job)
    
    # Assertions to confirm it was added
    jobs = service.list_jobs()
    assert len(jobs) == 1
    assert jobs[0].title == "Graduate Software Engineer"
    assert jobs[0].company == "Example Ltd"
