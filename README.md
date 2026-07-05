# UofC SWE Course Schedule Optimizer

A constraint-satisfaction based tool that generates conflict-free course
schedules for the UofC Software Engineering degree, given prerequisites,
time preferences, and courses already completed.

## Status: Scaffold

This is a working skeleton, not a finished project. Here's what's done
vs. what's left for you:

**Done:**
- Data models (`app/models.py`)
- Sample dataset (`data/courses.json`) - **placeholder/fabricated course
  info**, not verified against real UofC offerings. Replace with real data.
- Helper functions for time overlap and prereq checking (`app/solver.py`)
- FastAPI wiring (`app/main.py`)

**TODO (this is the actual project):**
1. **Implement `solve_schedule()` in `app/solver.py`** - the backtracking
   search itself. Detailed guidance is in the docstring. This is the core
   CSP algorithm and the part worth understanding deeply.
2. **Replace sample data** with real UofC SWE course data (calendar,
   Registrar's schedule builder, or D2L). Recommend scoping to just one
   term's offerings + the SWE degree map to start.
3. Add tests for the solver (edge cases: no valid schedule exists,
   circular-looking prereq chains, courses with only one section).
4. Build a minimal frontend (even a static HTML page hitting `/courses`
   and `/schedule` is enough for a demo).
5. Deploy (Render/Railway/Fly.io all have free tiers for small APIs).

## Setup

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Then visit `http://localhost:8000/docs` for interactive API docs.

## API

- `GET /courses` - list all courses in the dataset
- `POST /schedule` - generate a valid schedule

Example request body for `/schedule`:
```json
{
  "wanted_courses": ["ENSF 337", "SENG 371", "CPSC 457"],
  "completed_courses": ["ENSF 338", "SENG 300"],
  "avoid_before": "09:00"
}
```

## Design notes for your README/portfolio writeup

When you're done, write up:
- Why backtracking (vs. brute force or a SAT solver library) - the
  tradeoff between implementation clarity and scalability
- What the "most constrained variable first" heuristic buys you and why
- How you validated the solver's correctness (test cases matter here)
