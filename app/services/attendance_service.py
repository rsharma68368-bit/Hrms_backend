from datetime import date

from motor.motor_asyncio import AsyncIOMotorDatabase

from app.models.attendance_model import ATTENDANCE_COLLECTION
from app.schemas.attendance_schema import AttendanceCreate, AttendanceResponse
from app.services.employee_service import get_by_employee_id
from app.utils.exceptions import duplicate_attendance, employee_not_found


async def create_attendance(db: AsyncIOMotorDatabase, data: AttendanceCreate) -> AttendanceResponse:
    if not await get_by_employee_id(db, data.employee_id):
        raise employee_not_found(data.employee_id)
    coll = db[ATTENDANCE_COLLECTION]
    d_str = data.attendance_date.isoformat()
    if await coll.find_one({"employee_id": data.employee_id, "date": d_str}):
        raise duplicate_attendance(data.employee_id, d_str)
    doc = {
        "employee_id": data.employee_id,
        "date": d_str,
        "status": data.status.value,
    }
    r = await coll.insert_one(doc)
    doc["_id"] = r.inserted_id
    return _to_response(doc)


async def get_attendance_by_employee(db: AsyncIOMotorDatabase, employee_id: str) -> list[AttendanceResponse]:
    coll = db[ATTENDANCE_COLLECTION]
    out = []
    async for d in coll.find({"employee_id": employee_id}).sort("date", -1):
        out.append(_to_response(d))
    return out


async def list_all_attendance(db: AsyncIOMotorDatabase) -> list[AttendanceResponse]:
    coll = db[ATTENDANCE_COLLECTION]
    out = []
    async for d in coll.find().sort("date", -1):
        out.append(_to_response(d))
    return out


def _to_response(doc: dict) -> AttendanceResponse:
    return AttendanceResponse(
        id=str(doc["_id"]),
        employee_id=doc["employee_id"],
        date=date.fromisoformat(doc["date"]),
        status=doc["status"],
    )
