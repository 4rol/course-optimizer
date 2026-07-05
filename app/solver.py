"""
Course Schedule Solver - Constraint Satisfaction Problem (CSP)

This is the heart of the project. The helper functions below (time parsing,
overlap checking, prereq checking) are done for you. The core backtracking
search is left as a TODO - this is the piece you should implement yourself,
since it's what you'll be explaining in interviews.

CSP framing:
  - Variables: each course the student still needs
  - Domain: the list of available sections for that course
  - Constraints:
      1. No two chosen sections may have overlapping time slots
      2. Prereqs for a course must be in `completed_courses`
      3. Coreqs must also be scheduled in the same term
      4. (optional) Avoid time windows the student specified
"""

from datetime import datetime
from typing import List, Optional
from app.models import Course, Section, ScheduleRequest, ScheduledCourse


def parse_time(t: str) -> datetime:
    return datetime.strptime(t, "%H:%M")


def sections_overlap(a: Section, b: Section) -> bool:
    """Return True if two sections share a day AND their time ranges overlap."""
    shared_days = set(a.days) & set(b.days)
    if not shared_days:
        return False

    a_start, a_end = parse_time(a.start), parse_time(a.end)
    b_start, b_end = parse_time(b.start), parse_time(b.end)

    # Standard interval overlap check
    return a_start < b_end and b_start < a_end


def prereqs_satisfied(course: Course, completed: List[str]) -> bool:
    return all(p in completed for p in course.prereqs)


def within_time_window(section: Section, avoid_before: Optional[str], avoid_after: Optional[str]) -> bool:
    if avoid_before and parse_time(section.start) < parse_time(avoid_before):
        return False
    if avoid_after and parse_time(section.end) > parse_time(avoid_after):
        return False
    return True


def solve_schedule(
    courses: List[Course],
    request: ScheduleRequest
) -> Optional[List[ScheduledCourse]]:
    """
    Find a valid, non-conflicting schedule using backtracking search.

    TODO: implement this. Suggested approach:

    1. Filter `courses` down to just the ones in request.wanted_courses.
       - For each, check prereqs_satisfied(). If a course's prereqs aren't
         met, you should fail fast or flag it (don't silently drop it).

    2. Sort courses by domain size (number of valid sections) ascending.
       This is the "most constrained variable first" heuristic - it prunes
       the search tree faster. Not required for correctness, but you'll
       notice a real speed difference once you have more courses.

    3. Write a recursive backtrack(index, chosen_sections) function:
         - Base case: if index == len(courses), you've successfully
           scheduled everything -> return chosen_sections.
         - Otherwise, take courses[index], and for each of its sections
           that passes within_time_window() AND doesn't overlap with
           anything already in chosen_sections (use sections_overlap()),
           recursively try backtrack(index + 1, chosen_sections + [that section]).
         - If a recursive call succeeds, propagate that success up.
         - If none of the sections work, return None (triggers backtracking
           to the previous course to try a different section there).

    4. Don't forget coreqs - if a course has a coreq, you need to schedule
       both together and confirm they don't overlap with each other either.

    5. Convert the winning list of (course, section) pairs into
       List[ScheduledCourse] and return it.

    Return None if no valid schedule exists (that's a legitimate, expected
    outcome - your API layer should turn that into a friendly message,
    not an error).
    """
    raise NotImplementedError("Implement the backtracking search - see docstring above")
