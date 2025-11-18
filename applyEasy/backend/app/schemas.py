# app/schemas.py
from pydantic import BaseModel
from datetime import datetime
from uuid import UUID

class AppliedJobCreate(BaseModel):
    company_name: str
    role: str

class AppliedJob(BaseModel):
    id: UUID
    company_name: str
    role: str
    created_on: datetime
    updated_on: datetime
    deleted: bool

    class Config:
        from_attributes = True
