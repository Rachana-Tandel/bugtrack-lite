from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class BugCreate(BaseModel):
    title: str
    description: str
    steps_to_reproduce: str
    expected_result: str
    actual_result: str
    severity: str = "Medium"
    status: str = "Open"
    assigned_to: Optional[str] = None
    root_cause: Optional[str] = None


class BugUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    steps_to_reproduce: Optional[str] = None
    expected_result: Optional[str] = None
    actual_result: Optional[str] = None
    severity: Optional[str] = None
    status: Optional[str] = None
    assigned_to: Optional[str] = None
    root_cause: Optional[str] = None


class BugResponse(BaseModel):
    id: int
    title: str
    description: str
    steps_to_reproduce: str
    expected_result: str
    actual_result: str
    severity: str
    status: str
    assigned_to: Optional[str]
    root_cause: Optional[str]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class BugIntakeRequest(BaseModel):
    title: str
    description: str
    severity: str = "Medium"
    assigned_to: Optional[str] = None
    source_system: Optional[str] = "Manual JSON Intake"
    steps_to_reproduce: Optional[str] = None
    expected_result: Optional[str] = None
    actual_result: Optional[str] = None