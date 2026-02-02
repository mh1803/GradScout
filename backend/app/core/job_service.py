from typing import List
from app.core.models import Job

class JobService:
    def __init__(self):
        self.jobs: List[Job] = []

    def add_job(self, job: Job) -> Job:
        self.jobs.append(job)
        return job

    def list_jobs(self) -> List[Job]:
        return self.jobs
