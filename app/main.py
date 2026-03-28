from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import Base, engine
from app.routers import employees, metrics


@asynccontextmanager
async def lifespan(_app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="Salary Management API", lifespan=lifespan)
app.include_router(employees.router)
app.include_router(metrics.router)


@app.get("/health")
def health():
    return {"status": "ok"}
