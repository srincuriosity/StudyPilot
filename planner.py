from datetime import date


def generate_plan(
    name,
    goal,
    exam_date,
    study_hours,
    subjects,
    weak_topics,
    strong_topics
):

    today = date.today()

    days_left = (exam_date - today).days

    if days_left < 0:
        days_left = 0

    if len(subjects) == 0:
        hours_per_subject = 0
    else:
        hours_per_subject = round(
            study_hours / len(subjects),
            1
        )

    plan = f"""
Study Plan for {name}

Goal:
{goal}

Days Remaining:
{days_left}

Daily Study Hours:
{study_hours}

Subjects:
"""

    for subject in subjects:
        plan += f"\n• {subject} → {hours_per_subject} hrs"

    plan += f"""

Weak Topics:
{weak_topics}

Strong Topics:
{strong_topics}

Today's Advice:

✔ Start with your weakest topic.

✔ Revise yesterday before learning today.

✔ Solve practice questions every day.

✔ Stay consistent.

Built with ❤️ using StudyPilot.
"""

    return plan, days_left