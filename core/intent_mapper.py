# core/intent_mapper.py

# -------- TOPIC KEYWORDS --------
TOPIC_MAP = {
    "Courses": ["course", "courses", "subject", "subjects"],
    "Attendance": ["attendance", "absent", "presence"],
    "Exam results": ["result", "results", "grade", "grades", "marks", "score"],
    "Course registration": ["register", "registration", "enroll", "enrollment"],
    "Assignments": ["assignment", "assignments", "homework"],
    "Timetable": ["timetable", "schedule", "time table", "routine"],
    "Events": ["event", "events", "seminar", "workshop"]
}


# -------- INTENT KEYWORDS --------
def detect_intent(user_input):
    text = user_input.lower()

    if any(word in text for word in ["view", "show", "check", "open"]):
        return "ActionResponse"

    if any(word in text for word in [
        "course", "attendance", "result",
        "assignment", "timetable", "event"
    ]):
        return "InfoResponse"

    if any(word in text for word in ["bye", "goodbye"]):
        return "ClosingResponse"

    return "GreetingResponse"


# -------- TOPIC DETECTION --------
def detect_topic(user_input: str):
    text = user_input.lower()

    for topic, keywords in TOPIC_MAP.items():
        if any(word in text for word in keywords):
            return topic

    return "Courses"  # default fallback