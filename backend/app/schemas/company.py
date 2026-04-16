from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime
import uuid

class CompanyBase(BaseModel):
    name: str
    career_page_url: str
    scraper_type: str = "colly_static"
    scrape_interval_minutes: int = 60
    is_active: bool = True

class CompanyCreate(CompanyBase):
    pass

class CompanyResponse(CompanyBase):
    id: uuid.UUID
    last_scraped_at: Optional[datetime]
    
    model_config = ConfigDict(from_attributes=True)
