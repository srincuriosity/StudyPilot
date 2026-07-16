import streamlit as st

from planner import generate_plan
from validator import validate_inputs
from ui import show_dashboard
from score import calculate_score
from mission import generate_mission
from quotes import get_quote

def load_css():
    with open("style.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()


# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="StudyPilot",
    page_icon="📚",
    layout="wide"
)

st.title("📚 StudyPilot")

st.caption("Your AI Academic Operating System")

st.markdown(
    """
Plan smarter.
Study consistently.
Improve every day.
"""
)


# -----------------------------
# User Inputs
# -----------------------------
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
    min_value=1,
    max_value=12,
    value=6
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


# -----------------------------
# Generate Button
# -----------------------------
if st.button("🚀 Generate Study Plan"):

    valid, message = validate_inputs(
        student_name,
        subjects
    )

    if not valid:
        st.error(message)

    else:

        # Generate Study Plan
        plan, days_left = generate_plan(
            student_name,
            exam_goal,
            exam_date,
            study_hours,
            subjects,
            weak_topics,
            strong_topics
        )

        # Dashboard
        show_dashboard(
            student_name,
            exam_goal,
            days_left,
            study_hours,
            subjects
        )

        st.markdown("---")

        # Study Score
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

        st.markdown("### 📌 Feedback")

        for item in feedback:
            st.write(item)

        st.markdown("---")

        # Today's Mission
        st.subheader("🎯 Today's Mission")

        mission = generate_mission(
            subjects,
            study_hours,
            weak_topics
        )

        for item in mission:
            st.write(item)

        st.markdown("---")

        # Study Plan
        st.subheader("📋 Your Study Plan")

        st.text(plan)

        st.markdown("---")
st.subheader("💡 Today's Motivation")
st.info(get_quote())