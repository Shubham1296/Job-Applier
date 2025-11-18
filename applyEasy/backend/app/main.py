# main.py
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from . import models, schemas, curd as crud
from .database import SessionLocal, engine
from fastapi import FastAPI, BackgroundTasks
from .scripts.naukri_job_specific import run_naukri_script

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/jobs/", response_model=schemas.AppliedJob)
def create_job(job: schemas.AppliedJobCreate, db: Session = Depends(get_db)):
    return crud.create_applied_job(db, job)

@app.get("/jobs/", response_model=list[schemas.AppliedJob])
def read_jobs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_applied_jobs(db, skip=skip, limit=limit)

@app.post("/apply/roleScpecific")
def apply_roleScpecific(background_tasks: BackgroundTasks):
    background_tasks.add_task(run_naukri_script)
    return {"status": "Script started"}