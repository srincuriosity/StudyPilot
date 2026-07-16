import streamlit as st
from planner import generate_plan
from validator import validate_inputs
from ui import show_dashboard
from score import calculate_score

st.set_page_config(
    page_title="StudyPilot",
    page_icon="📚",
    layout="wide"
)

st.title("📚 StudyPilot")
st.subheader("Build your personalized study roadmap")

student_name = st.text_input("👤 Your Name")

exam_goal = st.selectbox(
    "🎯 Exam Goal",
    [
        "JEE",
        "NEET",
        "Boards",
        "UPSC",
        "Other"
    ]
)

exam_date = st.date_input("📅 Exam Date")

study_hours = st.slider(
    "⏰ Study Hours per Day",
    1,
    12,
    6
)

subjects = st.multiselect(
    "📚 Subjects",
    [
        "Physics",
        "Chemistry",
        "Mathematics",
        "Biology",
        "English",
        "Computer Science"
    ]
)

weak_topics = st.text_area(
    "⚠️ Weak Topics",
    placeholder="Example: Organic Chemistry, Rotation..."
)

strong_topics = st.text_area(
    "💪 Strong Topics",
    placeholder="Example: Algebra, Mechanics..."
)

if st.button("🚀 Generate Study Plan"):

    valid, message = validate_inputs(student_name, subjects)

    if not valid:
        st.error(message)

    else:

        plan, days_left = generate_plan(
            student_name,
            exam_goal,
            exam_date,
            study_hours,
            subjects,
            weak_topics,
            strong_topics
        )

        show_dashboard(
            student_name,
            exam_goal,
            days_left,
            study_hours,
            subjects
        )
        score, feedback = calculate_score(
    study_hours,
    subjects,
    weak_topics,
    days_left
)

st.subheader("⭐ Study Readiness Score")

st.progress(score / 100)

st.metric(
    "Your Score",
    f"{score}/100"
)

st.markdown("### Feedback")

for item in feedback:
    st.write(item)

    st.markdown("---")

    st.subheader("📋 Your Study Plan")

    st.text(plan)