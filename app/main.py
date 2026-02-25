import os
from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import employee_router, attendance_router
from app.core.database import connect_to_mongo, close_mongo_connection

load_dotenv()

BASE_PATH = (os.getenv("BASE_PATH") or "").strip().rstrip("/")


@asynccontextmanager
async def lifespan(app: FastAPI):
    await connect_to_mongo()
    yield
    await close_mongo_connection()


app = FastAPI(
    title="HRMS Lite API",
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
    redirect_slashes=True,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

if BASE_PATH:
    app.include_router(employee_router, prefix=BASE_PATH)
    app.include_router(attendance_router, prefix=BASE_PATH)
else:
    app.include_router(employee_router)
    app.include_router(attendance_router)


@app.get("/")
async def root():
    prefix = BASE_PATH + "/" if BASE_PATH else ""
    return {"message": "HRMS Lite API", "docs": f"{prefix}docs", "redoc": f"{prefix}redoc"}
