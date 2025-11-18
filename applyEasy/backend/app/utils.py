# app/utils.py
from sqlalchemy.orm import Session
from . import crud, schemas

def save_applied_job(db: Session, company_name: str, role: str):
    job = schemas.AppliedJobCreate(company_name=company_name, role=role)
    return crud.create_applied_job(db, job)
