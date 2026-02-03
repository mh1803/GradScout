from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

@dataclass
class Job:
    id: UUID
    title: str
    company: str
    location: str
    source: str
    url: str
    posted_at: datetime
    expires_at: datetime
    