import streamlit as st

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="StudyPilot",
    page_icon="📚",
    layout="centered"
)

# ==========================================
# HEADER
# ==========================================

st.title("📚 StudyPilot")

st.subheader("Plan Smarter. Learn Better.")

st.write("---")

st.markdown("""
Welcome to **StudyPilot**.

StudyPilot helps students create a personalized study plan using Artificial Intelligence.

### Features

- 📚 Personalized Study Plans
- 🧠 AI Suggestions
- ⏰ Daily Schedule
- 📈 Progress Tracking (Coming Soon)

---

**Project 001**

Built by **SrinCuriosity**
""")

st.success("🚀 Version 1.0 Development Started")