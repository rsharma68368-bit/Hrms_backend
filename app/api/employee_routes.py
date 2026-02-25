from fastapi import APIRouter, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.core.database import get_database
from app.schemas.employee_schema import EmployeeCreate, EmployeeResponse, EmployeeListResponse
from app.services.employee_service import create_employee, list_employees, delete_employee

router = APIRouter(prefix="/employees", tags=["employees"])


@router.post("", response_model=EmployeeResponse, status_code=201)
async def create(payload: EmployeeCreate, db: AsyncIOMotorDatabase = Depends(get_database)):
    return await create_employee(db, payload)


@router.get("", response_model=EmployeeListResponse)
async def list_all(db: AsyncIOMotorDatabase = Depends(get_database)):
    employees = await list_employees(db)
    return EmployeeListResponse(employees=employees, total=len(employees))


@router.delete("/{id}", status_code=204)
async def delete(id: str, db: AsyncIOMotorDatabase = Depends(get_database)):
    await delete_employee(db, id)
