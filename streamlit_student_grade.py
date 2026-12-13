import html

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Student Grade Dashboard", page_icon="🎓", layout="wide")

st.markdown("""
<style>
.header {background:#1f2a5c; border-bottom:6px solid #f2b705; border-radius:14px;
         padding:1.2rem 1.6rem; margin-bottom:1rem;}
.header h1 {color:#fff; font-size:1.8rem; margin:0; padding:0;}
div[data-testid="stMetric"] {border:2px solid #7c8ad6; border-radius:12px; padding:0.8rem 1rem;}
.report {display:flex; flex-wrap:wrap; align-items:center; gap:1.4rem; padding:1.2rem;
         margin-bottom:1rem; border:3px solid var(--grade); border-radius:16px;
         background:#fff; color:#1c1c28;}
.stamp {width:100px; height:100px; border-radius:50%; background:var(--grade); color:#fff;
        font-size:3.2rem; font-weight:800; display:flex; align-items:center; justify-content:center;}
.report p {margin:0.2rem 0; color:#1c1c28;}
.report .message {color:var(--grade); font-weight:600;}
</style>
<div class="header"><h1>Student Grade Dashboard</h1></div>
""", unsafe_allow_html=True)

COLOURS = {"S": "#ffab02", "A": "#15803d", "B": "#1d4ed8", "C": "#7e22ce",
           "D": "#c1b108", "E": "#812e0dcc", "F": "#f80202"}

MESSAGES = {
    "S": "Super Effort! You mastered the exam.",
    "A": "Great job! Keep up the good work!",
    "B": "Good effort! You're doing well.",
    "C": "Keep practicing! You're making progress.",
    "D": "You passed, but there's room for improvement.",
    "E": "You need to put in more effort.",
    "F": "Unfortunately, you failed. Keep working hard!",
}


def calculate_grade(marks):
    if marks == 100:
        return "S"
    for minimum, grade in [(90, "A"), (80, "B"), (70, "C"), (60, "D"), (50, "E")]:
        if marks >= minimum:
            return grade
    return "F"


def show_report(name, subject, marks):
    grade = calculate_grade(marks)
    if marks == 100:
        st.balloons()
    st.markdown(
        f'<div class="report" style="--grade: {COLOURS[grade]};">'
        f'<div class="stamp">{grade}</div><div>'
        f"<p>Student: <b>{html.escape(name)}</b></p>"
        f"<p>Subject: <b>{html.escape(subject)}</b></p>"
        f"<p>Marks: <b>{marks} / 100</b></p>"
        f'<p class="message">{MESSAGES[grade]}</p>'
        "</div></div>",
        unsafe_allow_html=True,
    )


def colour_grades(column):
    return [f"background-color:{COLOURS[g]}; color:white; font-weight:bold" for g in column]


# Records are kept for the current browser session, keyed by (name, subject)
students = st.session_state.setdefault("students", {})

latest = None
with st.sidebar:
    st.header("Add a student")
    with st.form("add_student", clear_on_submit=True):
        name = st.text_input("Student Name")
        subject = st.text_input("Subject")
        marks = st.slider("Marks Obtained", 0, 100, 50)
        submitted = st.form_submit_button("Add student")

    if submitted:
        name, subject = name.strip().title(), subject.strip().title()
        if not name or not subject:
            st.warning("Enter both the student name and the subject.")
        else:
            action = "Updated" if (name, subject) in students else "Added"
            students[(name, subject)] = marks
            st.success(f"{action} {name}: grade {calculate_grade(marks)}")
            latest = (name, subject, marks)

if latest:
    show_report(*latest)

if not students:
    st.info("No students yet. Add one using the form in the sidebar.")
    st.stop()

df = pd.DataFrame(
    [(n, s, m, calculate_grade(m)) for (n, s), m in students.items()],
    columns=["Name", "Subject", "Marks", "Grade"],
)

choice = st.selectbox("Show subject", ["All subjects"] + sorted(df["Subject"].unique()))
view = df if choice == "All subjects" else df[df["Subject"] == choice]

top = view.loc[view["Marks"].idxmax()]
low = view.loc[view["Marks"].idxmin()]

col1, col2, col3, col4 = st.columns(4)
col1.metric("Highest mark", int(top["Marks"]))
col1.caption(f"{top['Name']} ({top['Subject']})")
col2.metric("Lowest mark", int(low["Marks"]))
col2.caption(f"{low['Name']} ({low['Subject']})")
col3.metric("Average mark", f"{view['Marks'].mean():.1f}")
col4.metric("Pass rate", f"{(view['Marks'] >= 50).mean():.0%}")

table_tab, chart_tab = st.tabs(["Table", "Grade chart"])

with table_tab:
    st.dataframe(view.style.apply(colour_grades, subset=["Grade"]), hide_index=True)
    st.download_button("Download CSV", view.to_csv(index=False), "grades.csv", "text/csv")

with chart_tab:
    st.bar_chart(view["Grade"].value_counts().reindex(list(COLOURS), fill_value=0))

with st.expander("Remove students"):
    selected = st.multiselect(
        "Records to remove", list(students), format_func=lambda k: f"{k[0]} ({k[1]})"
    )
    if st.button("Remove selected", disabled=not selected):
        for key in selected:
            del students[key]
        st.rerun()