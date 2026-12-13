"""1-on-1 Study Help & Homework Support — Grades 8-12 + University (Bachelor's).
First session free. Subjects: Math, Science (Chemistry/Physics), Programming,
Analytics, Data Engineering. No English, no Biology.
"""
import json, urllib.parse
import streamlit as st

st.set_page_config(page_title="1-on-1 Study Help — Grades 8–12 & University", page_icon="🎓", layout="wide")
st.markdown("""<style>
.stApp{background:#0b1220;color:#e8eefc} h1,h2,h3{color:#fff!important}
section[data-testid="stSidebar"]{background:#111a2e} section[data-testid="stSidebar"] *{color:#e8eefc!important}
.card{background:#16223c;border:1px solid #2b3d63;border-radius:14px;padding:18px;margin:8px 0;color:#e8eefc}
.badge{background:#f59e0b;color:#111827;padding:4px 12px;border-radius:999px;font-weight:700}
</style>""", unsafe_allow_html=True)

SUBJECTS = {
    "📐 Math": ["Grade 8–12 Math", "Pre-Calculus", "Calculus", "University Calculus I/II", "Linear Algebra", "Discrete Math", "Statistics & Probability"],
    "🔬 Science": ["General Science", "Chemistry", "Physics", "University Chemistry", "University Physics"],
    "💻 Programming": ["Python", "Java / C / C++", "JavaScript & Web Basics", "Data Structures & Algorithms", "OOP & Software Design", "University CS Courses"],
    "📊 Analytics": ["Excel & Google Sheets", "SQL", "Power BI / Tableau", "Python: Pandas, NumPy, Matplotlib", "Statistics for Data Analysis", "Machine Learning Foundations"],
    "🛠️ Data Engineering": ["SQL & Databases", "ETL / ELT Pipelines", "APIs & Data Ingestion", "Google Cloud / Azure / AWS Basics", "Spark & Big Data Concepts", "Git & GitHub Workflows"],
}

with st.sidebar:
    st.title("🎓 Study Help")
    st.markdown("<span class='badge'>FIRST SESSION FREE</span>", unsafe_allow_html=True)
    st.write("Grades 8–12 + University (Bachelor's level)")
    st.write("📍 In-home (local, Calgary) or online\n\n🕐 Flexible weekday & weekend hours")
    st.divider()
    st.subheader("About your tutor")
    st.write("**Ehsan Ullah** — Senior Manager, Data Engineering & AI. 20+ years across aviation, government and manufacturing. M.Eng. + M.Sc. ICT. GCP Professional Cloud Architect, PMP, CISSP, CEH.")
    st.write("Real industry projects in Python, SQL, cloud data platforms and analytics — taught step-by-step, at your pace.")

st.title("1-on-1 Study Help & Homework Support")
st.subheader("Grades 8 to 12 + University (Bachelor's) — First Session Free")
st.write("Personalized 1-on-1 academic support. Your first session is completely free — we assess your student's needs and make sure it's a great fit before you commit to anything.")

c1, c2, c3, c4 = st.columns(4)
c1.metric("First session", "FREE"); c2.metric("Levels", "Gr 8–12 + Uni"); c3.metric("Format", "1-on-1"); c4.metric("Mode", "In-home / Online")

st.header("Subjects covered")
cols = st.columns(len(SUBJECTS))
for col, (subject, topics) in zip(cols, SUBJECTS.items()):
    with col:
        st.markdown(f"<div class='card'><b>{subject}</b><br>" + "<br>".join(f"• {t}" for t in topics) + "</div>", unsafe_allow_html=True)
st.caption("General homework & exam prep included in every subject. English and Biology are not offered.")

st.header("How it works")
s1, s2, s3 = st.columns(3)
s1.markdown("<div class='card'><b>1. Free first session</b><br>We assess level, gaps and learning style — no charge, no obligation.</div>", unsafe_allow_html=True)
s2.markdown("<div class='card'><b>2. Personal plan</b><br>A study plan matched to school curriculum, assignments and exam dates.</div>", unsafe_allow_html=True)
s3.markdown("<div class='card'><b>3. Weekly progress</b><br>Homework support, practice questions, and progress updates for parents.</div>", unsafe_allow_html=True)

st.header("📩 Book your free first class")
st.write("Message me with your student's grade and subjects to set up your free first class — or fill this in and send it as an email/message.")
with st.form("booking"):
    parent = st.text_input("Parent / student name")
    grade = st.selectbox("Grade / level", [f"Grade {g}" for g in range(8, 13)] + ["University Year 1", "University Year 2", "University Year 3", "University Year 4 (Bachelor's)", "Adult / Professional learner"])
    subjects = st.multiselect("Subjects", list(SUBJECTS.keys()))
    mode = st.radio("Session mode", ["Online", "In-home (local)"], horizontal=True)
    when = st.multiselect("Preferred times", ["Weekday evening", "Weekday daytime", "Saturday", "Sunday"])
    notes = st.text_area("What does your student need help with?", placeholder="e.g. Grade 11 Pre-Calculus, struggling with trig; exam in 3 weeks")
    submitted = st.form_submit_button("Prepare my free-session request")
if submitted:
    if not parent.strip() or not subjects:
        st.error("Please add your name and at least one subject.")
    else:
        msg = (f"Hi Ehsan, I'd like to book a FREE first 1-on-1 session.\n"
               f"Name: {parent}\nGrade/level: {grade}\nSubjects: {', '.join(subjects)}\n"
               f"Mode: {mode}\nPreferred times: {', '.join(when) or 'flexible'}\nNotes: {notes}")
        st.success("Your request is ready — send it with one tap:")
        st.code(msg)
        st.link_button("✉️ Email this request", "mailto:ehsan4u@gmail.com?subject=" + urllib.parse.quote("Free first tutoring session") + "&body=" + urllib.parse.quote(msg))
        st.download_button("⬇ Download request (.txt)", msg, "free-session-request.txt")

st.divider()
st.caption("Flexible weekday and weekend hours · In-home (local) or online · First session free for new students.")
