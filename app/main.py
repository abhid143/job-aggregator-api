from fastapi import FastAPI
from fastapi.security import HTTPBearer

from app.database.connection import engine
from app.database.base import Base

# Import models (VERY IMPORTANT)
from app.models import user_model, job_model, company_model, saved_job_model

# Import routes
from app.api import user_routes, job_routes, auth_routes

app = FastAPI(
    title="Job Aggregator API",
    version="0.1.0"
)

security = HTTPBearer()

# Create tables
Base.metadata.create_all(bind=engine)

# Include routers
app.include_router(auth_routes.router)
app.include_router(user_routes.router)
app.include_router(job_routes.router)


@app.get("/")
def root():
    return {"message": "Job Aggregator API running"}