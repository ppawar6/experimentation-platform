def can_work_off_campus(student):
    """
    Determines if a student can work off-campus.
    Returns a deterministic YES / NO decision with risk level.
    """

    # Rule applies only to F-1 students
    if student.get("visa") != "F1":
        return {
            "allowed": True,
            "reason": "Not an F-1 visa",
            "risk_level": "LOW"
        }

    # First academic year restriction
    if student.get("semester") == 1 and student.get("work_type") == "off-campus":
        return {
            "allowed": False,
            "reason": "F-1 students cannot work off-campus in their first academic year",
            "risk_level": "HIGH"
        }

    return {
        "allowed": True,
        "reason": "No restriction detected",
        "risk_level": "MEDIUM"
    }
