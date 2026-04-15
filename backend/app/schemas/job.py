from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime
import uuid

class JobBase(BaseModel):
    title: str
    location: Optional[str] = None
    link: str
    description_hash: Optional[str] = None
    status: str = "open"

class JobCreate(JobBase):
    company_id: uuid.UUID
    posted_at: Optional[datetime] = None

class JobResponse(JobBase):
    id: uuid.UUID
    company_id: uuid.UUID
    posted_at: Optional[datetime]
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)
