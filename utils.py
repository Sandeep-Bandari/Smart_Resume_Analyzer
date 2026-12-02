"""
=========================================
SMART RESUME ANALYZER
Utility Functions
=========================================
"""

import os
import shutil
import datetime


# ==========================================
# SAVE UPLOADED PDF
# ==========================================

def save_uploaded_resume(uploaded_file):

    os.makedirs("temp", exist_ok=True)

    file_path = os.path.join("temp", uploaded_file.name)

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    return file_path


# ==========================================
# DELETE TEMP FILE
# ==========================================

def delete_resume(file_path):

    if os.path.exists(file_path):
        os.remove(file_path)


# ==========================================
# CURRENT DATE & TIME
# ==========================================

def current_timestamp():

    return datetime.datetime.now()


# ==========================================
# FORMAT SCORE
# ==========================================

def format_score(score):

    return f"{round(score,2)}%"


# ==========================================
# STAR RATING
# ==========================================

def star_rating(score):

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
# RESUME LEVEL COLOR
# ==========================================

def level_color(level):

    if level == "Experienced":
        return "🟢"

    elif level == "Intermediate":
        return "🟡"

    return "🔵"


# ==========================================
# HR STATUS COLOR
# ==========================================

def hr_color(status):

    if status == "Highly Recommended":
        return "🟢"

    elif status == "Recommended":
        return "🟡"

    return "🔴"


# ==========================================
# CLEAN TEXT
# ==========================================

def clean_text(text):

    return " ".join(text.split())


# ==========================================
# SAFE VALUE
# ==========================================

def safe(value):

    if value is None:
        return "Not Available"

    if value == "":
        return "Not Available"

    return value


# ==========================================
# CONVERT LIST TO STRING
# ==========================================

def list_to_string(items):

    if not items:
        return "Not Available"

    return ", ".join(items)


# ==========================================
# CREATE REPORT DICTIONARY
# ==========================================

def create_report(
        name,
        email,
        phone,
        domain,
        resume_score,
        ats_score,
        match_score
):

    report = {

        "Name": name,
        "Email": email,
        "Phone": phone,
        "Predicted Domain": domain,
        "Resume Score": resume_score,
        "ATS Score": ats_score,
        "Job Match": match_score,
        "Generated On": str(current_timestamp())

    }

    return report