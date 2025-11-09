import datetime
import uuid
from sqlalchemy import Column, String, DateTime, Text, JSON, UniqueConstraint
from sqlalchemy.orm import declarative_base

Base = declarative_base()  # <--- this defines Base

class Mention(Base):
    __tablename__ = "mentions"
    __table_args__ = (UniqueConstraint("platform", "post_id", name="uix_platform_post"),)

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    platform = Column(String, nullable=False)
    post_id = Column(String, nullable=False)
    author_id = Column(String, nullable=True)
    author_name = Column(String, nullable=True)
    text = Column(Text, nullable=True)
    url = Column(String, nullable=True)
    created_at = Column(DateTime, nullable=True)
    fetched_at = Column(DateTime, default=datetime.datetime.utcnow)
    raw = Column(JSON, nullable=True)
