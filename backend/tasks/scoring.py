from datetime import datetime, date

"""
Smart Task Analyzer - Priority Scoring Engine

Score Range: 0 - 100 (higher score = higher priority)

Weights:
- Importance: 40%
- Urgency:    30%
- Effort:     20%
- Dependency: 10%

Rules:
- Past due dates → urgency = 100
- Lower estimated hours → higher effort score (quick wins)
- Tasks that are dependencies for others get higher score
"""

WEIGHTS = {
    "importance": 0.40,
    "urgency": 0.30,
    "effort": 0.20,
    "dependency": 0.10
}


def calculate_priority_score(task: dict) -> dict:
    """
    Accepts a SINGLE task dict and returns task with `score` and `explanation`
    """

    # ---------------------------------------
    # IMPORTANCE SCORE (scale 1..10 → 0..100)
    # ---------------------------------------
    importance = float(task.get("importance", 5))
    importance_score = importance * 10

    # ---------------------------------------
    # URGENCY SCORE
    # closer due date → higher urgency
    # past due → 100
    # ---------------------------------------
    urgency_score = 0
    due = task.get("due_date")

    if due:
        try:
            due_date = datetime.strptime(due, "%Y-%m-%d").date()
            today = date.today()
            diff = (due_date - today).days

            if diff < 0:
                urgency_score = 100
            else:
                urgency_score = max(10, 100 - diff * 3)  # decay factor

        except Exception:
            urgency_score = 50  # fallback for invalid date input
    else:
        urgency_score = 10  # no due date == low urgency

    # ---------------------------------------
    # EFFORT SCORE
    # lower hours → higher priority
    # ---------------------------------------
    hours = float(task.get("estimated_hours", 4) or 4)

    if hours <= 1:
        effort_score = 100
    elif hours <= 2:
        effort_score = 90
    elif hours <= 4:
        effort_score = 80
    elif hours <= 8:
        effort_score = 60
    else:
        effort_score = 40

    # ---------------------------------------
    # DEPENDENCY SCORE
    # if this task blocks others → higher priority
    # ---------------------------------------
    deps = task.get("dependencies") or []
    dependency_score = 100 if deps else 20

    # ---------------------------------------
    # FINAL WEIGHTED SCORE
    # ---------------------------------------
    score = (
        importance_score * WEIGHTS["importance"] +
        urgency_score * WEIGHTS["urgency"] +
        effort_score * WEIGHTS["effort"] +
        dependency_score * WEIGHTS["dependency"]
    )

    task["score"] = round(score, 2)
    task["explanation"] = (
        f"importance={importance_score:.1f}|"
        f"urgency={urgency_score:.1f}|"
        f"effort={effort_score:.1f}|"
        f"dependency={dependency_score:.1f}"
    )

    return task
