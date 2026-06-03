import streamlit as st
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'modules')))
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__))))

from resume_analyzer import extract_text_from_pdf, extract_text_from_docx, analyze_resume
from question_generator import generate_questions
from skill_gap import analyze_skill_gap
from speech_analyzer import analyze_answer, get_tips
from db_config import register_user, login_user

st.set_page_config(page_title="AI Interview Assistant", page_icon="🎯", layout="wide")

# Initialize session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user_name" not in st.session_state:
    st.session_state.user_name = ""
if "resume_scores" not in st.session_state:
    st.session_state.resume_scores = []
if "questions_generated" not in st.session_state:
    st.session_state.questions_generated = 0
if "skill_matches" not in st.session_state:
    st.session_state.skill_matches = []
if "activity_log" not in st.session_state:
    st.session_state.activity_log = []
if "answer_scores" not in st.session_state:
    st.session_state.answer_scores = []

# ─── LOGIN PAGE ───
if not st.session_state.logged_in:
    st.title("🎯 AI Interview Assistant")
    st.subheader("Your Personal Placement Preparation Tool")
    st.markdown("---")

    tab1, tab2 = st.tabs(["🔐 Login", "📝 Register"])

    with tab1:
        st.subheader("Login to Your Account")
        email = st.text_input("Email", key="login_email")
        password = st.text_input("Password", type="password", key="login_password")
        if st.button("🔐 Login"):
            if email == "" or password == "":
                st.error("Please enter email and password!")
            else:
                user = login_user(email, password)
                if user:
                    st.session_state.logged_in = True
                    st.session_state.user_name = user[1]
                    st.success(f"✅ Welcome back, {user[1]}!")
                    st.rerun()
                else:
                    st.error("❌ Invalid email or password!")

    with tab2:
        st.subheader("Create New Account")
        name = st.text_input("Full Name", key="reg_name")
        email = st.text_input("Email", key="reg_email")
        password = st.text_input("Password", type="password", key="reg_password")
        confirm = st.text_input("Confirm Password", type="password", key="reg_confirm")
        if st.button("📝 Register"):
            if name == "" or email == "" or password == "":
                st.error("Please fill all fields!")
            elif password != confirm:
                st.error("Passwords do not match!")
            else:
                success = register_user(name, email, password)
                if success:
                    st.success("✅ Account created! Please login.")
                else:
                    st.error("❌ Email already exists!")

# ─── MAIN APP ───
else:
    st.sidebar.title("🎯 AI Interview Assistant")
    st.sidebar.write(f"👤 Welcome, **{st.session_state.user_name}**!")
    st.sidebar.markdown("---")

    menu = st.sidebar.radio("Navigate", [
        "Home",
        "Resume Analyzer",
        "Interview Questions",
        "Speech Analyzer",
        "Skill Gap Detector",
        "Dashboard"
    ])

    st.sidebar.markdown("---")
    if st.sidebar.button("🚪 Logout"):
        st.session_state.logged_in = False
        st.session_state.user_name = ""
        st.rerun()

    # ─── HOME ───
    if menu == "Home":
        st.title(f"Welcome, {st.session_state.user_name}! 🎯")
        st.subheader("Your Personal Placement Preparation Tool")
        st.markdown("---")
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.info("📄 Resume Analyzer\nUpload resume and get ATS score")
        with col2:
            st.success("❓ Interview Questions\nGet AI generated questions")
        with col3:
            st.warning("🎤 Speech Analyzer\nPractice answers and get feedback")
        with col4:
            st.error("📊 Skill Gap Detector\nFind your missing skills")
        st.markdown("---")
        st.markdown("👈 Use the **sidebar** to navigate between modules")

    # ─── RESUME ANALYZER ───
    elif menu == "Resume Analyzer":
        st.title("📄 Resume Analyzer")
        st.markdown("---")
        role = st.selectbox("Select Your Target Role", [
            "Data Analyst", "AI Engineer", "Web Developer",
            "Full Stack Developer", "Data Scientist"
        ])
        uploaded_file = st.file_uploader("Upload Your Resume", type=["pdf", "docx"])
        if uploaded_file is not None:
            st.success("✅ File uploaded successfully!")
            with st.spinner("Analyzing your resume..."):
                if uploaded_file.name.endswith(".pdf"):
                    text = extract_text_from_pdf(uploaded_file)
                else:
                    text = extract_text_from_docx(uploaded_file)
                score, found_skills, missing_skills, suggestions = analyze_resume(text, role)

            st.session_state.resume_scores.append(score)
            st.session_state.activity_log.append(f"📄 Resume analyzed - {role} - Score: {score}/100")

            st.markdown("---")
            st.subheader("📊 ATS Score")
            if score >= 70:
                st.success(f"🎯 Your ATS Score: {score}/100")
            elif score >= 40:
                st.warning(f"⚠️ Your ATS Score: {score}/100")
            else:
                st.error(f"❌ Your ATS Score: {score}/100")
            st.progress(score/100)

            col1, col2 = st.columns(2)
            with col1:
                st.subheader("✅ Found Skills")
                if found_skills:
                    for skill in found_skills:
                        st.write(f"✅ {skill}")
                else:
                    st.write("No matching skills found")
            with col2:
                st.subheader("❌ Missing Skills")
                if missing_skills:
                    for skill in missing_skills:
                        st.write(f"❌ {skill}")
                else:
                    st.write("No missing skills!")

            st.markdown("---")
            st.subheader("💡 Suggestions")
            for s in suggestions:
                st.write(f"👉 {s}")

    # ─── INTERVIEW QUESTIONS ───
    elif menu == "Interview Questions":
        st.title("❓ Interview Question Generator")
        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            role = st.selectbox("Select Role", [
                "AI Engineer", "Data Analyst", "Web Developer",
                "Full Stack Developer", "Data Scientist",
                "Python Developer", "ML Engineer", "DevOps Engineer"
            ])
        with col2:
            difficulty = st.selectbox("Select Difficulty", [
                "Easy", "Medium", "Hard"
            ])
        if st.button("🎯 Generate Questions"):
            questions = generate_questions(role, difficulty)
            total = len(questions["technical"]) + len(questions["hr"]) + len(questions["aptitude"])
            st.session_state.questions_generated += total
            st.session_state.activity_log.append(f"❓ Questions generated - {role} - {difficulty}")

            st.markdown("---")
            st.subheader("💻 Technical Questions")
            for i, q in enumerate(questions["technical"], 1):
                st.write(f"**Q{i}.** {q}")
            st.markdown("---")
            st.subheader("🤝 HR Questions")
            for i, q in enumerate(questions["hr"], 1):
                st.write(f"**Q{i}.** {q}")
            st.markdown("---")
            st.subheader("🧮 Aptitude Questions")
            for i, q in enumerate(questions["aptitude"], 1):
                st.write(f"**Q{i}.** {q}")

    # ─── SPEECH ANALYZER ───
    elif menu == "Speech Analyzer":
        st.title("🎤 Answer Analyzer")
        st.markdown("---")

        st.subheader("💡 Interview Tips")
        tips = get_tips()
        for tip in tips:
            st.write(tip)

        st.markdown("---")
        st.subheader("📝 Practice Your Answer")

        question = st.selectbox("Select a Question to Practice", [
            "Tell me about yourself.",
            "What are your strengths and weaknesses?",
            "Why should we hire you?",
            "Describe a challenging project you worked on.",
            "Where do you see yourself in 5 years?",
            "What is machine learning?",
            "Explain a project you built.",
            "How do you handle pressure and deadlines?",
            "What motivates you?",
            "Describe your experience with Python."
        ])

        st.info(f"**Question:** {question}")
        answer = st.text_area("Type your answer here:", height=150,
                             placeholder="Write your answer as if you are speaking in an interview...")

        if st.button("🔍 Analyze My Answer"):
            if answer.strip() == "":
                st.error("Please write your answer first!")
            else:
                score, feedback, overall = analyze_answer(question, answer)

                st.session_state.answer_scores.append(score)
                st.session_state.activity_log.append(f"🎤 Answer analyzed - Score: {score}/100")

                st.markdown("---")
                st.subheader("📊 Answer Score")
                if score >= 80:
                    st.success(f"🌟 Your Score: {score}/100")
                elif score >= 60:
                    st.success(f"✅ Your Score: {score}/100")
                elif score >= 40:
                    st.warning(f"⚠️ Your Score: {score}/100")
                else:
                    st.error(f"❌ Your Score: {score}/100")
                st.progress(score/100)

                st.markdown("---")
                st.subheader("📋 Detailed Feedback")
                for f in feedback:
                    st.write(f)

                st.markdown("---")
                st.subheader("🎯 Overall Assessment")
                st.info(overall)

    # ─── SKILL GAP DETECTOR ───
    elif menu == "Skill Gap Detector":
        st.title("📊 Skill Gap Detector")
        st.markdown("---")
        role = st.selectbox("Select Your Target Role", [
            "Data Scientist", "AI Engineer", "Data Analyst",
            "Web Developer", "Full Stack Developer"
        ])
        st.subheader("Enter Your Current Skills")
        st.write("Type your skills separated by commas")
        user_input = st.text_area("Your Skills", height=100)
        if st.button("🔍 Analyze Skill Gap"):
            if user_input.strip() == "":
                st.error("Please enter your skills!")
            else:
                user_skills = user_input.split(",")
                matched, missing, courses, percentage = analyze_skill_gap(user_skills, role)
                st.session_state.skill_matches.append(percentage)
                st.session_state.activity_log.append(f"📊 Skill Gap - {role} - {percentage}% match")

                st.markdown("---")
                st.subheader("📈 Skill Match")
                if percentage >= 70:
                    st.success(f"🎯 You match {percentage}% of required skills!")
                elif percentage >= 40:
                    st.warning(f"⚠️ You match {percentage}% of required skills!")
                else:
                    st.error(f"❌ You match {percentage}% of required skills!")
                st.progress(percentage/100)

                col1, col2 = st.columns(2)
                with col1:
                    st.subheader("✅ Matched Skills")
                    if matched:
                        for skill in matched:
                            st.write(f"✅ {skill}")
                    else:
                        st.write("No matched skills found")
                with col2:
                    st.subheader("❌ Missing Skills")
                    if missing:
                        for skill in missing:
                            st.write(f"❌ {skill}")
                    else:
                        st.write("🎉 You have all required skills!")

                st.markdown("---")
                st.subheader("📚 Recommended Courses")
                if courses:
                    for item in courses:
                        st.write(f"🔹 **{item['skill'].title()}** → {item['course']}")
                else:
                    st.success("🎉 No courses needed!")

    # ─── DASHBOARD ───
    elif menu == "Dashboard":
        st.title("📈 Performance Dashboard")
        st.markdown("---")

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("📄 Resumes Analyzed", len(st.session_state.resume_scores))
        with col2:
            avg_score = int(sum(st.session_state.resume_scores) / len(st.session_state.resume_scores)) if st.session_state.resume_scores else 0
            st.metric("🎯 Avg ATS Score", f"{avg_score}/100")
        with col3:
            st.metric("❓ Questions Practiced", st.session_state.questions_generated)
        with col4:
            avg_match = int(sum(st.session_state.skill_matches) / len(st.session_state.skill_matches)) if st.session_state.skill_matches else 0
            st.metric("📊 Avg Skill Match", f"{avg_match}%")

        st.markdown("---")

        if st.session_state.resume_scores:
            st.subheader("📊 ATS Score History")
            st.line_chart(st.session_state.resume_scores)

        if st.session_state.answer_scores:
            st.subheader("🎤 Answer Score History")
            st.line_chart(st.session_state.answer_scores)

        if st.session_state.skill_matches:
            st.subheader("📈 Skill Match History")
            st.line_chart(st.session_state.skill_matches)

        st.markdown("---")
        st.subheader("📋 Recent Activity")
        if st.session_state.activity_log:
            for activity in reversed(st.session_state.activity_log):
                st.write(f"✅ {activity}")
        else:
            st.info("No activity yet!")