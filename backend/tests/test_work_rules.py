from app.rules.work_rules import can_work_off_campus


def test_first_semester_off_campus_not_allowed():
    student = {
        "visa": "F1",
        "semester": 1,
        "work_type": "off-campus"
    }

    decision = can_work_off_campus(student)

    assert decision["allowed"] is False
    assert decision["risk_level"] == "HIGH"


def test_non_f1_student_not_restricted():
    student = {
        "visa": "H1B",
        "semester": 1,
        "work_type": "off-campus"
    }

    decision = can_work_off_campus(student)

    assert decision["allowed"] is True
