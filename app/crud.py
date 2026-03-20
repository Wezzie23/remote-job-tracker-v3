from sqlalchemy.orm import Session
from . import models, schemas


def get_job_by_url(db: Session, url: str):
    return db.query(models.Job).filter(models.Job.url == url).first()


def create_job(db: Session, job: schemas.JobCreate):
    existing_job = get_job_by_url(db, str(job.url))
    if existing_job:
        return existing_job, False

    db_job = models.Job(
        title=job.title,
        company=job.company,
        location=job.location,
        job_type=job.job_type,
        description=job.description,
        url=str(job.url),
        source=job.source or "manual"
    )
    db.add(db_job)
    db.commit()
    db.refresh(db_job)
    return db_job, True


def get_jobs(db: Session):
    return db.query(models.Job).order_by(models.Job.created_at.desc()).all()


def get_jobs_by_location(db: Session, location: str):
    return (
        db.query(models.Job)
        .filter(models.Job.location.ilike(f"%{location}%"))
        .order_by(models.Job.created_at.desc())
        .all()
    )


def get_jobs_by_title(db: Session, title: str):
    return (
        db.query(models.Job)
        .filter(models.Job.title.ilike(f"%{title}%"))
        .order_by(models.Job.created_at.desc())
        .all()
    )