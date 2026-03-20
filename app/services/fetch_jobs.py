import requests
from sqlalchemy.orm import Session
from app import crud, schemas

REMOTIVE_API_URL = "https://remotive.com/api/remote-jobs"


def fetch_remotive_jobs():
    response = requests.get(REMOTIVE_API_URL, timeout=30)
    response.raise_for_status()
    data = response.json()
    return data.get("jobs", [])


def normalize_remotive_job(job: dict) -> dict:
    return {
        "title": job.get("title"),
        "company": job.get("company_name"),
        "location": job.get("candidate_required_location", "Remote"),
        "job_type": job.get("job_type", "Unknown"),
        "description": job.get("description"),
        "url": job.get("url"),
        "source": "remotive"
    }


def ingest_remotive_jobs(db: Session):
    jobs = fetch_remotive_jobs()

    added_count = 0
    skipped_count = 0

    for job in jobs:
        normalized = normalize_remotive_job(job)

        if not normalized["title"] or not normalized["company"] or not normalized["url"]:
            skipped_count += 1
            continue

        try:
            job_schema = schemas.JobCreate(**normalized)
            _, created = crud.create_job(db, job_schema)

            if created:
                added_count += 1
            else:
                skipped_count += 1

        except Exception:
            skipped_count += 1

    return {
        "fetched": len(jobs),
        "added": added_count,
        "skipped": skipped_count
    }