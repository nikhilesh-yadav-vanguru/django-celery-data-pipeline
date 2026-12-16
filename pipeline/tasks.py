"""Core pipeline logic, kept framework-light so it is easy to test."""
import pandas as pd

def clean_records(records: list[dict]) -> pd.DataFrame:
    df = pd.DataFrame(records)
    if df.empty:
        return df
    df = df.drop_duplicates()
    df["amount"] = pd.to_numeric(df.get("amount", 0), errors="coerce").fillna(0)
    df["status"] = df.get("status", "pending").fillna("pending").str.lower()
    return df[df["amount"] >= 0]

def summarize(records: list[dict]) -> dict:
    df = clean_records(records)
    if df.empty:
        return {"total_records": 0, "total_amount": 0.0, "by_status": {}}
    return {
        "total_records": int(len(df)),
        "total_amount": float(df["amount"].sum()),
        "by_status": df.groupby("status")["amount"].sum().to_dict(),
    }

# Celery task wrapper (used when running with Django + Redis)
try:
    from celery import shared_task

    @shared_task
    def process_batch(records: list[dict], job_id=None) -> dict:
        result = summarize(records)
        if job_id:
            from .models import ProcessingJob
            ProcessingJob.objects.filter(id=job_id).update(status='completed', total_records=result['total_records'], total_amount=result['total_amount'], summary=result)
        return result
except Exception:
    process_batch = summarize
