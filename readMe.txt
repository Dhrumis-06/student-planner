Smart Student Planner
=====================

A beginner-friendly Streamlit app that divides
study time equally among subjects.

Files:
- app.py: Streamlit application
- requirements.txt: Python dependency
- requirement.txt: Alternate dependency filename
- readme.txt: Instructions

Requirements: Python 3 and pip.

Run locally:
1. Open a terminal in this folder.
2. Install dependencies:
   python -m pip install -r requirements.txt
3. Start the app:
   python -m streamlit run app.py
4. Open the local URL shown in the terminal.

Move the sliders to select the number of subjects,
daily study hours and days until exams.

Calculations:
Total hours = daily study hours * days until exams
Hours per subject = total hours / number of subjects
Daily hours per subject = daily study hours / subjects

No database or API keys are needed.
The plan assumes equal study time for all subjects
and does not include breaks.