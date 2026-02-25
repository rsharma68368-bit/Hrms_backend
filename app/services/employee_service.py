from datetime import datetime

from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.models.employee_model import EMPLOYEE_COLLECTION
from app.schemas.employee_schema import EmployeeCreate, EmployeeResponse
from app.utils.exceptions import duplicate_employee, employee_not_found, invalid_id


async def create_employee(db: AsyncIOMotorDatabase, data: EmployeeCreate) -> EmployeeResponse:
    coll = db[EMPLOYEE_COLLECTION]
    if await coll.find_one({"employee_id": data.employee_id}):
        raise duplicate_employee(data.employee_id)
    doc = {
        "employee_id": data.employee_id,
        "name": data.name,
        "email": data.email,
        "department": data.department,
        "created_at": datetime.utcnow(),
    }
    r = await coll.insert_one(doc)
    doc["_id"] = r.inserted_id
    return _to_response(doc)


async def list_employees(db: AsyncIOMotorDatabase) -> list[EmployeeResponse]:
    coll = db[EMPLOYEE_COLLECTION]
    out = []
    async for d in coll.find().sort("created_at", -1):
        out.append(_to_response(d))
    return out


async def delete_employee(db: AsyncIOMotorDatabase, id: str):
    if not ObjectId.is_valid(id):
        raise invalid_id()
    coll = db[EMPLOYEE_COLLECTION]
    r = await coll.delete_one({"_id": ObjectId(id)})
    if r.deleted_count == 0:
        raise employee_not_found(id)


async def get_by_employee_id(db: AsyncIOMotorDatabase, employee_id: str) -> dict | None:
    return await db[EMPLOYEE_COLLECTION].find_one({"employee_id": employee_id})


def _to_response(doc: dict) -> EmployeeResponse:
    return EmployeeResponse(
        id=str(doc["_id"]),
        employee_id=doc["employee_id"],
        name=doc["name"],
        email=doc["email"],
        department=doc["department"],
        created_at=doc["created_at"],
    )
