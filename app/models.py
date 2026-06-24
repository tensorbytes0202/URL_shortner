from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from app.database import Base


class URL(Base):
    __tablename__ = "urls"

    id = Column(Integer, primary_key=True, index=True)

    long_url = Column(String, nullable=False)

    short_code = Column(String(20), unique=True)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )