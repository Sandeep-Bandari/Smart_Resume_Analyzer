"""
=========================================================
SMART RESUME ANALYZER
Main Application
==========================================================
"""

import streamlit as st
import pandas as pd
import plotly.express as px

from database import *
from resume_parser import *
from ml_model import *
from recommendation import *
from utils import *


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Smart Resume Analyzer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# DATABASE INITIALIZATION
# =====================================================

create_database()

# =====================================================
# SESSION STATE
# =====================================================

if "analysis_done" not in st.session_state:
    st.session_state.analysis_done = False

if "resume_data" not in st.session_state:
    st.session_state.resume_data = {}

# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.title("🚀 Smart Resume Analyzer")

    st.markdown("---")

    page = st.radio(
        "Navigation",
        [
            "📄 Resume Analyzer",
            "👨‍💼 Admin Dashboard",
        ]
    )


# =====================================================
# RESUME ANALYZER
# =====================================================

if page == "📄 Resume Analyzer":

    st.title("Resume Analyzer")

    st.markdown("---")

    uploaded_resume = st.file_uploader(
        "Upload Resume (PDF)",
        type=["pdf"]
    )

    job_description = st.text_area(
        "Paste Job Description",
        height=220
    )

    analyze = st.button(
        "🚀 Analyze Resume",
        use_container_width=True
    )

    if analyze:

        if uploaded_resume is None:

            st.error("Please upload resume.")

            st.stop()

        if job_description.strip() == "":

            st.error("Please paste Job Description.")

            st.stop()

        st.info("Reading Resume...")

        resume_path = save_uploaded_resume(uploaded_resume)

        resume_text = pdf_reader(resume_path)

        st.success("Resume Loaded Successfully")

        st.info("Extracting Information...")

        name = extract_name(resume_text)

        email = extract_email(resume_text)

        phone = extract_phone(resume_text)

        linkedin = extract_linkedin(resume_text)

        github = extract_github(resume_text)

        pages = page_count(resume_text)

        education = extract_education(resume_text)

        experience = has_experience(resume_text)

        certificates = extract_certifications(resume_text)

        projects = has_projects(resume_text)

        skills = extract_skills(resume_text)

        domain = predict_domain(resume_text)

        level = get_user_level(pages)

        ats_score = calculate_ats_score(

            resume_text,

            skills,

            education,

            experience,

            linkedin,

            github,

            projects,

            certificates,

            job_description

        )

        match_score = calculate_job_match(
            resume_text,
            job_description
        )

        resume_score = calculate_resume_score(
            resume_text,
            skills,
            match_score
        )

        strength = resume_strength(
            resume_score
        )

        recommendation, recommendation_msg = hiring_recommendation(

            resume_score,

            ats_score,

            match_score

        )

        missing_skills = get_missing_skills(
            skills,
            domain
        )

        matched_skills = get_matched_skills(
            resume_text,
            job_description
        )

        courses = get_courses(domain)

        tips = resume_tips(resume_score)

        interview = interview_tips(domain)

        hr_status, hr_message = hr_recommendation(
            resume_score,
            match_score
        )

        report = overall_summary(
            name,
            domain,
            resume_score,
            match_score
        )

        upload_time = current_timestamp()

        insert_user(
            name,
            email,
            phone,
            linkedin,
            github,
            education,
            experience,
            certificates,
            projects,
            domain,
            level,
            resume_score,
            ats_score,
            match_score,
            skills,
            missing_skills,
            pages,
            upload_time
        )

        delete_resume(resume_path)

        st.session_state.analysis_done = True

        st.session_state.resume_data = {

            "name": name,

            "email": email,

            "phone": phone,

            "linkedin": linkedin,

            "github": github,

            "education": education,

            "experience": experience,

            "certificates": certificates,

            "projects": projects,

            "skills": skills,

            "domain": domain,

            "level": level,

            "resume_score": resume_score,

            "ats_score": ats_score,

            "match_score": match_score,

            "strength": strength,

            "recommendation": recommendation,

            "recommendation_msg": recommendation_msg,

            "missing_skills": missing_skills,

            "courses": courses,

            "tips": tips,

            "interview": interview,

            "hr_status": hr_status,

            "hr_message": hr_message,

            "report": report

        }

        if st.session_state.analysis_done:
            data = st.session_state.resume_data

            st.markdown("---")

            st.header("Resume Analysis Report")

            c1, c2, c3 = st.columns(3)

            with c1:
                st.metric(
                    "Resume Score",
                    f"{data['resume_score']}/100"
                )

            with c2:
                st.metric(
                    "ATS Score",
                    f"{data['ats_score']}/100"
                )

            with c3:
                st.metric(
                    "Job Match",
                    f"{data['match_score']}%"
                )

            st.markdown("---")

            st.subheader("📈 Overall Performance")

            overall = round(

                (

                        data["resume_score"] +

                        data["ats_score"] +

                        data["match_score"]

                ) / 3,

                2

            )

            st.metric(

                "Overall Performance",

                f"{overall}%"

            )

            if overall >= 85:

                st.success("🌟 Excellent Resume")

            elif overall >= 70:

                st.info("👍 Good Resume")

            elif overall >= 50:

                st.warning("⚠️ Average Resume")

            else:

                st.error("❌ Needs Improvement")

            st.markdown("---")

            st.subheader("Candidate Information")

            left, right = st.columns(2)

            with left:
                st.write("**Name:**", data["name"])

                st.write("**Email:**", data["email"])

                st.write("**Phone:**", data["phone"])

                st.write("**Experience:**", data["experience"])

                st.write("**Education:**", data["education"])

            with right:
                st.write("**LinkedIn:**", data["linkedin"])

                st.write("**GitHub:**", data["github"])

                st.write("**Predicted Domain:**", data["domain"])

                st.write("**User Level:**", data["level"])

                st.write("**Resume Strength:**", data["strength"])

                st.markdown("---")

                st.subheader("🛠 Extracted Skills")

                if data["skills"]:

                    skill_cols = st.columns(3)

                    for i, skill in enumerate(data["skills"]):
                        with skill_cols[i % 3]:
                            st.success(skill)

                else:

                    st.warning("No skills detected.")

                st.markdown("---")

                st.subheader("📊 Skills Analysis")

                skill_df = pd.DataFrame({

                    "Skill": data["skills"],

                    "Count": [1] * len(data["skills"])

                })

                fig_skill = px.bar(

                    skill_df,

                    x="Skill",

                    y="Count",

                    color="Skill",

                    text="Skill",

                    title="Extracted Skills"

                )

                st.plotly_chart(
                    fig_skill,
                    use_container_width=True
                )

                st.markdown("---")

                st.subheader("✅ Resume Checklist")

                checklist = {

                    "Email": data["email"] != "Not Found",

                    "Phone": data["phone"] != "Not Found",

                    "LinkedIn": data["linkedin"] != "Not Found",

                    "Education": len(data["education"]) > 0,

                    "Skills": len(data["skills"]) > 0,

                    "Projects": data["projects"],

                    "Certificates": len(data["certificates"]) > 0

                }

                for item, status in checklist.items():

                    if status:

                        st.success(f"✔ {item}")

                    else:

                        st.error(f"✘ {item}")

                st.subheader("🎯 Hiring Recommendation")

                st.success(data["recommendation"])

                st.info(data["recommendation_msg"])

                st.markdown("---")

                st.subheader("❌ Missing Skills")

                if missing_skills:

                    cols = st.columns(3)

                    for i, skill in enumerate(missing_skills):
                        with cols[i % 3]:
                            st.error(skill)

                else:

                    st.success("No Missing Skills")

                st.markdown("---")

                st.subheader("✅ Matched Skills")

                if matched_skills:

                    cols = st.columns(3)

                    for i, skill in enumerate(matched_skills):
                        with cols[i % 3]:
                            st.success(skill)

                else:

                    st.info("No Matching Skills Found")

                st.markdown("---")

                st.subheader("📚 Recommended Courses")

                if data["courses"]:

                    for course in data["courses"]:
                        st.info(f"{course[0]}  ({course[1]})")

                else:

                    st.warning("No course recommendations available.")

                st.markdown("---")

                st.subheader("💡 Resume Improvement Tips")

                for tip in data["tips"]:
                    st.write("✔", tip)

                st.markdown("---")

                st.subheader("🎯 Interview Preparation Tips")

                for tip in data["interview"]:
                    st.write("👉", tip)

                st.markdown("---")

                st.subheader("💡 Smart Resume Recommendations")

                tips = generate_resume_tips(data)

                for tip in tips:
                    st.info(tip)

                st.markdown("---")

                st.subheader("👨‍💼 HR Recommendation")

                st.success(data["hr_status"])

                st.info(data["hr_message"])

                st.markdown("---")

                st.subheader("📊 Resume Score Visualization")

                chart_data = pd.DataFrame({

                    "Category": [

                        "Resume Score",

                        "ATS Score",

                        "Job Match"

                    ],

                    "Score": [

                        data["resume_score"],

                        data["ats_score"],

                        data["match_score"]

                    ]

                })

                fig = px.bar(

                    chart_data,

                    x="Category",

                    y="Score",

                    text="Score",

                    color="Category"

                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

                st.markdown("---")

                st.success("✅ Resume Analysis Completed Successfully")

                st.markdown("---")

                st.subheader("📋 Analysis Summary")

                summary = data["report"]

                st.json(summary)

                st.markdown("---")

                report_text = f"""
                SMART RESUME ANALYZER REPORT

                ====================================

                Candidate Name : {data['name']}

                Email : {data['email']}

                Phone : {data['phone']}

                Predicted Domain : {data['domain']}

                Resume Level : {data['level']}

                Resume Score : {data['resume_score']}

                ATS Score : {data['ats_score']}

                Job Match : {data['match_score']}

                Resume Strength : {data['strength']}

                Skills :

                {', '.join(data['skills'])}

                Missing Skills :

                {', '.join(data['missing_skills'])}

                HR Recommendation :

                {data['hr_status']}

                {data['hr_message']}

                ====================================

                Generated By

                Smart Resume Analyzer
                """

                st.download_button(

                    "📥 Download Report",

                    report_text,

                    file_name="Resume_Report.txt",

                    mime="text/plain"

                )

# =====================================================
# ADMIN DASHBOARD
# =====================================================

elif page == "👨‍💼 Admin Dashboard":

    st.title("👨‍💼 Admin Dashboard")

    st.markdown("---")

    username = st.text_input("Username")

    password = st.text_input(
        "Password",
        type="password"
    )

    login = st.button("Login")

    if login:

        if username == "sandeep" and password == "sandy123":

            st.success("Login Successful")

            users = fetch_users()

            if len(users) == 0:

                st.warning("No Records Found.")

            else:

                columns = [
                    "ID",
                    "Name",
                    "Email",
                    "Phone",
                    "LinkedIn",
                    "GitHub",
                    "Education",
                    "Experience",
                    "Certificates",
                    "Projects",
                    "Predicted Field",
                    "User Level",
                    "Resume Score",
                    "ATS Score",
                    "Match Score",
                    "Skills",
                    "Missing Skills",
                    "Pages",
                    "Upload Time"
                ]

                df = pd.DataFrame(users, columns=columns)

                st.subheader("Overall Statistics")

                c1, c2, c3 = st.columns(3)

                with c1:
                    st.metric(
                        "Total Users",
                        len(df)
                    )

                with c2:
                    st.metric(
                        "Average Resume Score",
                        round(df["Resume Score"].mean(),2)
                    )

                with c3:
                    st.metric(
                        "Average ATS Score",
                        round(df["ATS Score"].mean(),2)
                    )

                st.markdown("---")

                st.subheader("Search Candidate")

                keyword = st.text_input(
                    "Search by Name"
                )

                if keyword:

                    df = df[
                        df["Name"].str.contains(
                            keyword,
                            case=False,
                            na=False
                        )
                    ]

                st.dataframe(
                    df,
                    use_container_width=True
                )

                # ==========================================
                # CANDIDATE RANKING
                # ==========================================

                st.markdown("---")

                st.subheader("🏆 Candidate Ranking")

                ranking_df = df.copy()

                ranking_df["Overall Score"] = (

                        ranking_df["Resume Score"] * 0.4 +

                        ranking_df["ATS Score"] * 0.3 +

                        ranking_df["Match Score"] * 0.3

                ).round(2)

                ranking_df = ranking_df.sort_values(

                    by="Overall Score",

                    ascending=False

                ).reset_index(drop=True)

                ranking_df.insert(

                    0,

                    "Rank",

                    range(1, len(ranking_df) + 1)

                )

                st.dataframe(

                    ranking_df[

                        [

                            "Rank",

                            "Name",

                            "Predicted Field",

                            "Resume Score",

                            "ATS Score",

                            "Match Score",

                            "Overall Score"

                        ]

                    ],

                    use_container_width=True

                )

                st.markdown("---")

                st.subheader("🥇 Top 3 Candidates")

                top3 = ranking_df.head(3)

                for i, row in top3.iterrows():

                    if i == 0:
                        medal = "🥇"

                    elif i == 1:
                        medal = "🥈"

                    else:
                        medal = "🥉"

                    st.success(

                        f"{medal} {row['Name']} "

                        f"({row['Predicted Field']}) "

                        f"- Overall Score : {row['Overall Score']}"

                    )

                st.markdown("---")

                st.subheader("📊 Predicted Domain Distribution")

                domain_count = (
                    df["Predicted Field"]
                    .value_counts()
                    .reset_index()
                )

                domain_count.columns = [
                    "Domain",
                    "Count"
                ]

                fig1 = px.pie(
                    domain_count,
                    names="Domain",
                    values="Count",
                    title="Predicted Domains"
                )

                st.plotly_chart(
                    fig1,
                    use_container_width=True
                )

                st.markdown("---")

                st.subheader("📈 Resume Score Distribution")

                fig2 = px.bar(
                    df,
                    x="Name",
                    y="Resume Score",
                    color="Predicted Field",
                    text="Resume Score"
                )

                st.plotly_chart(
                    fig2,
                    use_container_width=True
                )

                st.markdown("---")

                st.subheader("📈 ATS Score Distribution")

                fig3 = px.bar(
                    df,
                    x="Name",
                    y="ATS Score",
                    color="User Level",
                    text="ATS Score"
                )

                st.plotly_chart(
                    fig3,
                    use_container_width=True
                )

                st.markdown("---")

                st.subheader("📈 Job Match Distribution")

                fig4 = px.line(
                    df,
                    x="Name",
                    y="Match Score",
                    markers=True
                )

                st.plotly_chart(
                    fig4,
                    use_container_width=True
                )

                st.markdown("---")

                st.subheader("🏆 Top Candidates")

                top_df = df.sort_values(
                    by="Resume Score",
                    ascending=False
                )

                st.dataframe(
                    top_df.head(10),
                    use_container_width=True
                )

                st.markdown("---")

                st.subheader("📥 Download Resume Records")

                csv = df.to_csv(index=False).encode("utf-8")

                st.download_button(
                    label="📥 Download CSV",
                    data=csv,
                    file_name="resume_records.csv",
                    mime="text/csv"
                )

                st.markdown("---")

                st.subheader("📌 Dashboard Insights")

                highest_resume = df["Resume Score"].max()

                highest_match = df["Match Score"].max()

                highest_ats = df["ATS Score"].max()

                c1, c2, c3 = st.columns(3)

                with c1:
                    st.metric(
                        "Highest Resume Score",
                        highest_resume
                    )

                with c2:
                    st.metric(
                        "Highest ATS Score",
                        highest_ats
                    )

                with c3:
                    st.metric(
                        "Highest Match Score",
                        highest_match
                    )

                st.markdown("---")

                st.subheader("📈 Domain Wise Statistics")

                domain_avg = (
                    df.groupby("Predicted Field")[
                        ["Resume Score", "ATS Score", "Match Score"]
                    ]
                    .mean()
                    .reset_index()
                )

                st.dataframe(
                    domain_avg,
                    use_container_width=True
                )

                fig5 = px.bar(
                    domain_avg,
                    x="Predicted Field",
                    y="Resume Score",
                    color="Predicted Field",
                    text="Resume Score",
                    title="Average Resume Score by Domain"
                )

                st.plotly_chart(
                    fig5,
                    use_container_width=True
                )

                st.markdown("---")

                if st.button("🔄 Refresh Dashboard"):

                    st.rerun()

                st.success("Dashboard Loaded Successfully ✅")

        else:

            st.error("Invalid Username or Password")


# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.caption(
    "© 2026 Smart Resume Analyzer | MCA Final Year Project | Developed using Python, Streamlit, spaCy, TF-IDF, Logistic Regression and MySQL."
)

