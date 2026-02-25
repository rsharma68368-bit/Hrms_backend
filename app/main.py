import os
from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api import employee_router, attendance_router, dashboard_router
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


@app.exception_handler(404)
async def not_found_handler(request: Request, _):
    return JSONResponse(
        status_code=404,
        content={"detail": "not found", "path": request.url.path, "base_path": BASE_PATH or "(none)"},
    )


if BASE_PATH:
    app.include_router(employee_router, prefix=BASE_PATH)
    app.include_router(attendance_router, prefix=BASE_PATH)
    app.include_router(dashboard_router, prefix=BASE_PATH)
else:
    app.include_router(employee_router)
    app.include_router(attendance_router)
    app.include_router(dashboard_router)


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/")
async def root():
    prefix = BASE_PATH + "/" if BASE_PATH else ""
    return {
        "message": "HRMS Lite API",
        "docs": f"{prefix}docs",
        "redoc": f"{prefix}redoc",
        "health": "/health",
        "employees": f"{prefix}employees",
        "attendance": f"{prefix}attendance",
    }


if BASE_PATH:

    @app.get(BASE_PATH)
    async def base():
        prefix = BASE_PATH + "/"
        return {
            "message": "HRMS Lite API",
            "docs": f"{prefix}docs",
            "redoc": f"{prefix}redoc",
            "health": "/health",
            "employees": f"{prefix}employees",
            "attendance": f"{prefix}attendance",
        }
