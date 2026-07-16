def calculate_score(
    study_hours,
    subjects,
    weak_topics,
    days_left
):
    """
    Returns:
    score (0-100)
    feedback list
    """

    score = 0

    feedback = []

    # Study Hours
    if study_hours >= 6:
        score += 30
        feedback.append("✅ Great daily study hours.")
    elif study_hours >= 4:
        score += 20
        feedback.append("👍 Good study consistency.")
    else:
        score += 10
        feedback.append("⚠️ Increase study hours.")

    # Subjects
    if len(subjects) >= 3:
        score += 20
        feedback.append("✅ Good subject coverage.")
    else:
        score += 10
        feedback.append("📚 Consider adding more subjects if needed.")

    # Weak Topics
    if weak_topics.strip():
        score += 20
        feedback.append("✅ You identified weak topics.")
    else:
        feedback.append("⚠️ Mention weak topics for a better plan.")

    # Days Remaining
    if days_left > 180:
        score += 30
        feedback.append("✅ Plenty of preparation time.")
    elif days_left > 90:
        score += 20
        feedback.append("⏳ Stay consistent.")
    else:
        score += 10
        feedback.append("🔥 Time is limited. Focus on revision.")

    return score, feedback