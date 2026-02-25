from fastapi import APIRouter, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.core.database import get_database
from app.schemas.attendance_schema import (
    AttendanceCreate,
    AttendanceResponse,
    AttendanceListResponse,
    AllAttendanceListResponse,
)
from app.services.attendance_service import (
    create_attendance,
    get_attendance_by_employee,
    list_all_attendance,
)

router = APIRouter(prefix="/attendance", tags=["attendance"])


@router.post("", response_model=AttendanceResponse, status_code=201)
async def create(payload: AttendanceCreate, db: AsyncIOMotorDatabase = Depends(get_database)):
    return await create_attendance(db, payload)


@router.get("", response_model=AllAttendanceListResponse)
async def list_all(db: AsyncIOMotorDatabase = Depends(get_database)):
    items = await list_all_attendance(db)
    return AllAttendanceListResponse(attendance=items, total=len(items))


@router.get("/{employee_id}", response_model=AttendanceListResponse)
async def get_by_employee(employee_id: str, db: AsyncIOMotorDatabase = Depends(get_database)):
    items = await get_attendance_by_employee(db, employee_id)
    return AttendanceListResponse(employee_id=employee_id, attendance=items, total=len(items))
