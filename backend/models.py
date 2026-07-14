from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime
from database import Base


class Bug(Base):
    __tablename__ = "bugs"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String, nullable=False)
    description = Column(Text, nullable=False)

    steps_to_reproduce = Column(Text, nullable=False)
    expected_result = Column(Text, nullable=False)
    actual_result = Column(Text, nullable=False)

    severity = Column(String, default="Medium")
    status = Column(String, default="Open")
    assigned_to = Column(String, nullable=True)

    root_cause = Column(Text, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow)