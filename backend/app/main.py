from fastapi import FastAPI
from pydantic import BaseModel, HttpUrl
from uuid import uuid4
from datetime import datetime, timezone, timedelta
from app.core.models import Job
from app.core.job_service import JobService

app = FastAPI(title="GradScout API")

# Service instance
job_service = JobService()

# Expiry duration in days
DAYS_UNTIL_EXPIRATION = 30

# Pydantic model for job creation
class JobCreate(BaseModel):
    title: str
    company: str
    location: str
    source: str
    url: HttpUrl
    posted_at: datetime

@app.get("/")
def root():
    return {"message": "Welcome to GradScout API!"}

@app.get("/jobs")
def list_jobs():
    return job_service.list_jobs()

@app.post("/jobs")
def create_job(job_create: JobCreate):

    expires_at = job_create.posted_at + timedelta(days=DAYS_UNTIL_EXPIRATION)
    
    # Convert JobCreate Pydantic model to Job dataclass
    job = Job(
        id=uuid4(),
        title=job_create.title,
        company=job_create.company,
        location=job_create.location,
        source=job_create.source,
        url=str(job_create.url),
        posted_at=job_create.posted_at,
        expires_at=expires_at
    )
    job_service.add_job(job)
    return job
