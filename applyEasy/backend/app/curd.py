# app/crud.py
from sqlalchemy.orm import Session
from . import models, schemas

def create_applied_job(db: Session, job: schemas.AppliedJobCreate):
    db_job = models.AppliedJob(**job.dict())
    db.add(db_job)
    db.commit()
    db.refresh(db_job)
    return db_job
