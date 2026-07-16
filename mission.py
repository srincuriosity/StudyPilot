def generate_mission(subjects, study_hours, weak_topics):
    """
    Generate today's study mission.
    """

    mission = []

    if len(subjects) == 0:
        return mission

    hours_per_subject = round(study_hours / len(subjects), 1)

    for subject in subjects:
        mission.append(
            f"📚 {subject} — {hours_per_subject} hour(s)"
        )

    if weak_topics.strip():
        mission.append("")
        mission.append("🎯 Priority:")
        mission.append(weak_topics)

    mission.append("")
    mission.append("✅ Solve 30 Practice Questions")
    mission.append("✅ Revise Yesterday's Notes")
    mission.append("✅ Take a 10-minute Break Every Hour")

    return mission