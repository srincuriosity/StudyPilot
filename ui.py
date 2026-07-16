import streamlit as st


def show_dashboard(
    name,
    goal,
    days_left,
    hours,
    subjects
):

    st.header(f"👋 Welcome, {name}")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("🎯 Goal", goal)
        st.metric("📅 Days Left", days_left)

    with col2:
        st.metric("⏰ Daily Study", f"{hours} hrs")
        st.metric("📚 Subjects", len(subjects))