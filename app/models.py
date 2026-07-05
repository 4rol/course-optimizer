from pydantic import BaseModel
from typing import List


class Section(BaseModel):
    section_id: str
    days: List[str]
    start: str  # "HH:MM" 24hr format
    end: str
    seats: int


class Course(BaseModel):
    code: str
    title: str
    prereqs: List[str] = []
    coreqs: List[str] = []
    sections: List[Section]


class ScheduleRequest(BaseModel):
    wanted_courses: List[str]       # course codes the student still needs
    completed_courses: List[str] = []  # courses already passed (for prereq checks)
    avoid_before: str = None        # e.g. "09:00" -> no classes before this time
    avoid_after: str = None         # e.g. "17:00" -> no classes after this time


class ScheduledCourse(BaseModel):
    code: str
    section_id: str
    days: List[str]
    start: str
    end: str


class ScheduleResponse(BaseModel):
    valid: bool
    schedule: List[ScheduledCourse] = []
    message: str = ""
