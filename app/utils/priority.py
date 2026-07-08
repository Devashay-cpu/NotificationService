from app.exceptions.custom_exceptions import InvalidPriorityException
PRIORITY_ORDER = {
    "CRITICAL": 1,
    "HIGH": 2,
    "NORMAL": 3,
    "LOW": 4
}


def validate_priority(priority: str):
    priority = priority.upper()

    if priority not in PRIORITY_ORDER:
        raise InvalidPriorityException("Invalid Priority")

    return priority