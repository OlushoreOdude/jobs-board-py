from fastapi import FastAPI
from src.api.routes.jobs import router as jobs_router

app = FastAPI(title="Jobs Board API")

app.include_router(jobs_router)


    