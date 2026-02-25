from enum import Enum

ATTENDANCE_COLLECTION = "attendance"


class AttendanceStatus(str, Enum):
    PRESENT = "Present"
    ABSENT = "Absent"
