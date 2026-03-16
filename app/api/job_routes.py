from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.services.job_service import fetch_jobs
from app.models.job_model import Job
from app.models.saved_job_model import SavedJob
from app.core.security import get_current_user

router = APIRouter(prefix="/jobs", tags=["Jobs"])


# -----------------------------
# Search Jobs (Third Party API)
# -----------------------------
@router.get("/")
def search_jobs(
        keyword: str,
        location: str = None,
        page: int = 1,
        current_user=Depends(get_current_user)
):
    jobs = fetch_jobs(keyword, location, page)
    return jobs


# -----------------------------
# Save Job
# -----------------------------
@router.post("/save")
def save_job(
        title: str,
        company: str,
        location: str,
        url: str,
        db: Session = Depends(get_db),
        current_user=Depends(get_current_user)
):

    # save job in jobs table
    job = Job(
        title=title,
        company=company,
        location=location,
        url=url
    )

    db.add(job)
    db.commit()
    db.refresh(job)

    saved_job = SavedJob(
        user_id=current_user.id,
        job_id=job.id
    )

    db.add(saved_job)
    db.commit()

    return {"message": "Job saved successfully"}


# -----------------------------
# Get Saved Jobs
# -----------------------------
@router.get("/saved")
def get_saved_jobs(
        db: Session = Depends(get_db),
        current_user=Depends(get_current_user)
):

    saved_jobs = db.query(SavedJob).filter(
        SavedJob.user_id == current_user.id
    ).all()

    return saved_jobs


# -----------------------------
# Delete Saved Job
# -----------------------------
@router.delete("/saved/{job_id}")
def delete_saved_job(
        job_id: int,
        db: Session = Depends(get_db),
        current_user=Depends(get_current_user)
):

    saved_job = db.query(SavedJob).filter(
        SavedJob.user_id == current_user.id,
        SavedJob.job_id == job_id
    ).first()

    if not saved_job:
        raise HTTPException(status_code=404, detail="Saved job not found")

    db.delete(saved_job)
    db.commit()

    return {"message": "Saved job removed"}