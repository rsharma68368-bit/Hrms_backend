from fastapi import HTTPException


def bad_request(msg: str = "Bad request"):
    return HTTPException(status_code=400, detail=msg)


def not_found(msg: str = "Not found"):
    return HTTPException(status_code=404, detail=msg)


def duplicate_employee(employee_id: str):
    return bad_request(f"Employee '{employee_id}' already exists")


def duplicate_attendance(employee_id: str, d: str):
    return bad_request(f"Attendance for '{employee_id}' on '{d}' already recorded")


def invalid_id():
    return bad_request("Invalid id format")


def employee_not_found(identifier: str):
    return not_found(f"Employee '{identifier}' not found")
