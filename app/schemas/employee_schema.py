from datetime import datetime

from pydantic import BaseModel, EmailStr, Field, field_validator


class EmployeeCreate(BaseModel):
    employee_id: str = Field(..., min_length=1)
    name: str = Field(..., min_length=1)
    email: EmailStr
    department: str = Field(..., min_length=1)

    @field_validator("employee_id", "name", "department")
    @classmethod
    def strip_str(cls, v: str) -> str:
        return v.strip() if v else v


class EmployeeResponse(BaseModel):
    id: str
    employee_id: str
    name: str
    email: str
    department: str
    created_at: datetime

    model_config = {"from_attributes": True}


class EmployeeListResponse(BaseModel):
    employees: list[EmployeeResponse]
    total: int
