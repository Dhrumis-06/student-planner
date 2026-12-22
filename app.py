import streamlit as st

st.set_page_config(
    page_title="Smart Student Planner",
    page_icon="📚"
)

st.title("📚 Smart Student Planner")
st.write(
    "Plan your exam preparation by dividing "
    "study time equally among subjects."
)

# Get study details using sliders
st.header("Study Details")

subjects = st.slider("Number of subjects", 1, 15, 5)
daily_hours = st.slider("Daily study hours", 1, 16, 4)
days = st.slider("Days until exams", 1, 90, 30)

# Calculate available study time
total_hours = daily_hours * days
hours_per_subject = total_hours / subjects
daily_hours_per_subject = daily_hours / subjects

# Display the results
st.header("Your Study Plan")

col1, col2 = st.columns(2)

col1.metric("Total study hours", f"{total_hours} hrs")
col2.metric(
    "Hours per subject",
    f"{hours_per_subject:.2f} hrs"
)

st.metric(
    "Daily hours per subject",
    f"{daily_hours_per_subject:.2f} hrs"
)

st.write(
    f"Study for approximately "
    f"{daily_hours_per_subject * 60:.1f} minutes "
    f"per subject each day."
)

st.caption(
    "This plan assumes equal time for all subjects "
    "and does not include breaks."
)