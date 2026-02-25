from datetime import date

from pydantic import BaseModel, Field, field_validator

from app.models.attendance_model import AttendanceStatus


class AttendanceCreate(BaseModel):
    employee_id: str = Field(..., min_length=1)
    attendance_date: date = Field(..., alias="date")
    status: AttendanceStatus

    model_config = {"populate_by_name": True}

    @field_validator("employee_id")
    @classmethod
    def strip_str(cls, v: str) -> str:
        return v.strip() if v else v


class AttendanceResponse(BaseModel):
    id: str
    employee_id: str
    attendance_date: date = Field(..., alias="date", serialization_alias="date")
    status: str

    model_config = {"from_attributes": True, "populate_by_name": True}


class AttendanceListResponse(BaseModel):
    employee_id: str
    attendance: list[AttendanceResponse]
    total: int


class AllAttendanceListResponse(BaseModel):
    attendance: list[AttendanceResponse]
    total: int
