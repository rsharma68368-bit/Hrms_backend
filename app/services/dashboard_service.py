from datetime import date

from motor.motor_asyncio import AsyncIOMotorDatabase

from app.models.attendance_model import ATTENDANCE_COLLECTION
from app.models.employee_model import EMPLOYEE_COLLECTION


async def get_dashboard_stats(db: AsyncIOMotorDatabase) -> dict:
    total_employees = await db[EMPLOYEE_COLLECTION].count_documents({})
    today = date.today().isoformat()
    present_today = await db[ATTENDANCE_COLLECTION].count_documents(
        {"date": today, "status": "Present"}
    )
    absent_today = total_employees - present_today
    return {
        "total_employees": total_employees,
        "present_today": present_today,
        "absent_today": absent_today,
    }
