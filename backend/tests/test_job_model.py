import sys
from pathlib import Path

# Add backend folder to Python path so Python can find 'app'
sys.path.append(str(Path(__file__).resolve().parent.parent))

from uuid import uuid4
from datetime import datetime, timezone
from app.core.models import Job

def test_can_create_job():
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

    assert job.title == "Graduate Software Engineer"
