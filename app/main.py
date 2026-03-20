from app.services.fetch_jobs import ingest_remotive_jobs
from fastapi import FastAPI, Depends, Query
from fastapi.responses import JSONResponse
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session
from .database import SessionLocal, engine, Base
from . import schemas, crud
from contextlib import asynccontextmanager
from app.services.scheduler import start_scheduler, stop_scheduler

Base.metadata.create_all(bind=engine)

#app = FastAPI(title="Remote Job Tracker API")
@asynccontextmanager
async def lifespan(app: FastAPI):
    start_scheduler()
    yield
    stop_scheduler()


app = FastAPI(lifespan=lifespan)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"message": "Remote Job Tracker API is running"}

@app.get("/health")
def health():
    return {"status": "ok", "app": "running"}

@app.get("/health/db")
def health_db(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {"status": "ok", "database": "connected"}
    except SQLAlchemyError as exc:
        return JSONResponse(
            status_code=503,
            content={
                "status": "error",
                "database": "unavailable",
                "detail": str(exc)
            }
        )

@app.post("/jobs", response_model=schemas.JobResponse)
def create_job(job: schemas.JobCreate, db: Session = Depends(get_db)):
    saved_job, _ = crud.create_job(db=db, job=job)
    return saved_job

@app.get("/jobs", response_model=list[schemas.JobResponse])
def read_jobs(
    location: str | None = Query(default=None),
    title: str | None = Query(default=None),
    db: Session = Depends(get_db)
):
    if location:
        return crud.get_jobs_by_location(db, location)
    if title:
        return crud.get_jobs_by_title(db, title)
    return crud.get_jobs(db)

@app.post("/jobs/fetch")
def fetch_jobs(db: Session = Depends(get_db)):
    result = ingest_remotive_jobs(db)
    return {
        "message": "Job fetch completed successfully",
        "result": result
    }
