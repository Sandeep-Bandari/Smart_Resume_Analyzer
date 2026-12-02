"""
=========================================
SMART RESUME ANALYZER
Recommendation Module
=========================================
"""

from courses_data import *


# ==========================================
# COURSE RECOMMENDATION
# ==========================================

def get_courses(domain):

    if domain == "Data Science":
        return ds_courses

    elif domain == "Web Development":
        return web_courses

    elif domain == "Android Developer":
        return android_courses

    elif domain == "iOS Developer":
        return ios_courses

    elif domain == "Database Developer":
        return db_courses

    elif domain == "SAP BTP Integration Developer":
        return sap_courses

    elif domain == "Python Developer":

        return [
            ("Python Programming Masterclass", "Udemy"),
            ("Python for Everybody", "Coursera"),
            ("Django Web Development", "Udemy"),
            ("Flask Bootcamp", "Udemy"),
            ("REST API using Python", "Coursera")
        ]

    elif domain == "Java Developer":

        return [
            ("Core Java", "Udemy"),
            ("Spring Boot", "Udemy"),
            ("Java Collections", "Coursera"),
            ("Hibernate", "Udemy"),
            ("Java JDBC", "Oracle")
        ]

    return []


# ==========================================
# HR RECOMMENDATION
# ==========================================

def hr_recommendation(resume_score, match_score):

    if resume_score >= 85 and match_score >= 80:
        return (
            "Highly Recommended",
            "Excellent resume. Strong candidate for interview."
        )

    elif resume_score >= 70:
        return (
            "Recommended",
            "Good profile with minor improvements required."
        )

    elif resume_score >= 50:
        return (
            "Average",
            "Improve technical skills and projects."
        )

    return (
        "Needs Improvement",
        "Resume needs significant improvements."
    )


# ==========================================
# INTERVIEW TIPS
# ==========================================

def interview_tips(domain):

    tips = {

        "Data Science":[
            "Practice Python coding.",
            "Learn Machine Learning concepts.",
            "Prepare SQL queries.",
            "Understand Statistics."
        ],

        "Web Development":[
            "Practice HTML CSS JavaScript.",
            "Build React projects.",
            "Learn REST APIs.",
            "Understand Node.js."
        ],

        "Database Developer":[
            "Practice SQL queries.",
            "Normalization.",
            "Joins.",
            "Stored Procedures."
        ],

        "Android Developer":[
            "Practice Kotlin.",
            "Android Studio.",
            "Firebase.",
            "Material Design."
        ],

        "iOS Developer":[
            "Swift Programming.",
            "Xcode.",
            "UIKit.",
            "SwiftUI."
        ],

        "Python Developer":[
            "OOP Concepts.",
            "Flask.",
            "Django.",
            "API Development."
        ],

        "Java Developer":[
            "Collections.",
            "Spring Boot.",
            "JDBC.",
            "Multithreading."
        ],

        "SAP BTP Integration Developer":[
            "SAP BTP.",
            "Cloud Integration.",
            "REST APIs.",
            "SOAP.",
            "OData.",
            "RFC.",
            "IDoc."
        ]
    }

    return tips.get(domain, [])


# ==========================================
# SMART RESUME RECOMMENDATIONS
# ==========================================

def generate_resume_tips(data):

    tips = []

    # LinkedIn
    if data["linkedin"] == "Not Found":
        tips.append("🔹 Add your LinkedIn profile to improve recruiter visibility.")

    # GitHub
    if data["github"] == "Not Found":
        tips.append("🔹 Add your GitHub profile if you have coding projects.")

    # Projects
    if not data["projects"]:
        tips.append("🔹 Add at least two academic or personal projects.")

    # Skills
    if len(data["skills"]) < 8:
        tips.append("🔹 Include more technical skills relevant to your domain.")

    # Certificates
    if not data["certificates"]:
        tips.append("🔹 Add relevant certifications to strengthen your profile.")

    # Resume Score
    if data["resume_score"] < 80:
        tips.append("🔹 Improve your resume formatting and add more achievements.")

    # ATS
    if data["ats_score"] < 80:
        tips.append("🔹 Include more keywords from the Job Description to improve ATS score.")

    # Experience
    if data["experience"] == "Fresher":
        tips.append("🔹 Mention internships, workshops, hackathons, or freelance work.")

    if len(tips) == 0:
        tips.append("✅ Excellent Resume! Keep it updated regularly.")

    return tips


# ==========================================
# RESUME IMPROVEMENT
# ==========================================

def resume_improvements(score):

    suggestions = []

    if score < 40:

        suggestions.extend([
            "Add Career Objective.",
            "Mention Technical Skills.",
            "Include Academic Projects.",
            "Add Internship Experience.",
            "Improve Resume Formatting."
        ])

    elif score < 70:

        suggestions.extend([
            "Add Certifications.",
            "Improve Project Description.",
            "Increase Technical Skills.",
            "Add Achievements."
        ])

    else:

        suggestions.extend([
            "Resume looks professional.",
            "Keep learning latest technologies.",
            "Maintain updated resume."
        ])

    return suggestions


# ==========================================
# STAR RATING
# ==========================================

def get_star_rating(score):

    if score >= 90:
        return "⭐⭐⭐⭐⭐"

    elif score >= 75:
        return "⭐⭐⭐⭐"

    elif score >= 60:
        return "⭐⭐⭐"

    elif score >= 40:
        return "⭐⭐"

    return "⭐"


# ==========================================
# FINAL SUMMARY
# ==========================================

def overall_summary(
        name,
        domain,
        resume_score,
        match_score
):

    rating = get_star_rating(resume_score)

    status, recommendation = hr_recommendation(
        resume_score,
        match_score
    )

    summary = {

        "Candidate": name,

        "Predicted Domain": domain,

        "Resume Score": resume_score,

        "Job Match": match_score,

        "Rating": rating,

        "HR Status": status,

        "Recommendation": recommendation

    }

    return summary