import json
from pathlib import Path
from fastapi import FastAPI
from app.models import Course, ScheduleRequest, ScheduleResponse
from app.solver import solve_schedule

app = FastAPI(title="UofC SWE Course Schedule Optimizer")

DATA_PATH = Path(__file__).parent.parent / "data" / "courses.json"


def load_courses() -> list[Course]:
    with open(DATA_PATH) as f:
        raw = json.load(f)
    return [Course(**c) for c in raw["courses"]]


@app.get("/courses")
def list_courses():
    """Return all courses in the dataset - useful for building the frontend picker."""
    return load_courses()


@app.post("/schedule", response_model=ScheduleResponse)
def generate_schedule(request: ScheduleRequest):
    courses = load_courses()
    result = solve_schedule(courses, request)

    if result is None:
        return ScheduleResponse(
            valid=False,
            message="No valid schedule found - try relaxing your constraints (e.g. time windows) or check prerequisites."
        )

    return ScheduleResponse(valid=True, schedule=result)


@app.get("/")
def root():
    return {"status": "ok", "docs": "/docs"}
