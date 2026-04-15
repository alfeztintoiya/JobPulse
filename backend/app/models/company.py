from datetime import datetime
from typing import List, TYPE_CHECKING, Optional
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, Boolean, DateTime

from app.models.base import Base, UUIDMixin

if TYPE_CHECKING:
    from app.models.job import Job
    from app.models.subscription import Subscription

class Company(Base, UUIDMixin):
    __tablename__ = "companies"

    name: Mapped[str] = mapped_column(String, unique=True, index=True)
    career_page_url: Mapped[str] = mapped_column(String)
    scraper_type: Mapped[str] = mapped_column(String, default="colly_static")
    scrape_interval_minutes: Mapped[int] = mapped_column(Integer, default=60)
    last_scraped_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    # Relationships
    jobs: Mapped[List["Job"]] = relationship("Job", back_populates="company", cascade="all, delete-orphan")
    subscribers: Mapped[List["Subscription"]] = relationship("Subscription", back_populates="company", cascade="all, delete-orphan")
