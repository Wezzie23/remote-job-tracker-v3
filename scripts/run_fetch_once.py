from app.database import SessionLocal
from app.services.fetch_jobs import ingest_remotive_jobs


def main():
    db = SessionLocal()
    try:
        result = ingest_remotive_jobs(db)
        print("Fetch completed")
        print(result)
    finally:
        db.close()


if __name__ == "__main__":
    main()