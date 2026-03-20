from apscheduler.schedulers.background import BackgroundScheduler
from app.database import SessionLocal
from app.services.fetch_jobs import ingest_remotive_jobs

scheduler = BackgroundScheduler()


def scheduled_job_fetch():
    db = SessionLocal()
    try:
        result = ingest_remotive_jobs(db)
        print("Scheduled fetch completed:", result)
    except Exception as e:
        print("Scheduled fetch failed:", str(e))
    finally:
        db.close()


def start_scheduler():
    if not scheduler.running:
        scheduler.add_job(
            scheduled_job_fetch,
            trigger="interval",
            minutes=30,
            id="job_fetcher",
            replace_existing=True
        )
        scheduler.start()
        print("Scheduler started: job fetch runs every 30 minutes")


def stop_scheduler():
    if scheduler.running:
        scheduler.shutdown()
        print("Scheduler stopped")