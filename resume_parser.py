# ============================================
# SMART RESUME ANALYZER
# Resume Parser Module
# ============================================

import re

from pdfminer.high_level import extract_text


# ============================================
# READ PDF
# ============================================

def pdf_reader(pdf_path):

    text = extract_text(pdf_path)

    return text


# ============================================
# EXTRACT EMAIL
# ============================================

def extract_email(text):

    pattern = r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'

    match = re.search(pattern, text)

    if match:

        return match.group()

    return "Not Found"


# ============================================
# EXTRACT PHONE
# ============================================

def extract_phone(text):

    pattern = r'(\+91[\-\s]?)?[6-9]\d{9}'

    match = re.search(pattern, text)

    if match:

        return match.group()

    return "Not Found"


# ============================================
# EXTRACT LINKEDIN
# ============================================

def extract_linkedin(text):

    # Remove unwanted line breaks
    text = text.replace("\n", " ")

    # LinkedIn URL Pattern
    pattern = r"(https?://)?(www\.)?linkedin\.com/in/[A-Za-z0-9\-_/]+"

    match = re.search(pattern, text, re.IGNORECASE)

    if match:

        link = match.group(0)

        # Add https:// if missing
        if not link.startswith("http"):
            link = "https://" + link

        return link

    return "Not Found"

# ============================================
# EXTRACT GITHUB
# ============================================

def extract_github(text):

    pattern = r'https?://(www\.)?github\.com/[A-Za-z0-9_-]+'

    match = re.search(pattern, text)

    if match:

        return match.group()

    return "Not Found"


# ============================================
# EXTRACT NAME
# ============================================

def extract_name(text):

    lines = text.split("\n")

    for line in lines[:12]:

        line = line.strip()

        if len(line.split()) >= 2 and len(line.split()) <= 3:

            if line.replace(" ", "").isalpha():

                return line

    return "Not Found"


# ============================================
# PAGE COUNT
# ============================================

def page_count(text):

    return text.count("\f") + 1


# ============================================
# EDUCATION
# ============================================

def extract_education(text):

    text = text.lower()

    education = []

    education_patterns = {

        "MCA":[
            "mca",
            "master of computer applications",
            "masters of computer applications",
            "Master of Computer Applications",
            "master in computer applications"
        ],

        "B.Tech":[
            "b.tech",
            "btech",
            "bachelor of technology"
        ],

        "B.Sc":[
            "b.sc",
            "bsc",
            "bachelor of science"
        ],

        "BCA":[
            "bca",
            "bachelor of computer applications"
        ],

        "Intermediate":[
            "intermediate",
            "12th",
            "xii"
        ],

        "SSC":[
            "ssc",
            "10th",
            "secondary school",
            "high school"
        ],

        "M.Sc": [
            "m.sc",
            "msc",
            "M.sc"
        ]

    }

    for degree, patterns in education_patterns.items():

        for p in patterns:

            if p in text:

                if degree not in education:

                    education.append(degree)

                break

    return education

# ============================================
# EXPERIENCE
# ============================================

import re

def has_experience(text):

    text = text.lower()

    # Look for patterns like "2 years", "3+ years", etc.
    pattern = r'(\d+)\+?\s*(year|years|yr|yrs)'

    match = re.search(pattern, text)

    if match:

        years = int(match.group(1))

        if years == 0:
            return "Fresher"

        elif years <= 1:
            return "0–1 Years"

        elif years <= 3:
            return "1–3 Years"

        elif years <= 5:
            return "3–5 Years"

        else:
            return "5+ Years"

    # Detect internship only
    if "internship" in text or "intern" in text:
        return "Internship Experience"

    # Default
    return "Fresher"

# ============================================
# CERTIFICATIONS
# ============================================

def extract_certifications(text):

    certs = []

    keywords = [

        "certification",

        "certificate",

        "coursera",

        "udemy",

        "nptel",

        "aws",

        "azure",

        "google"

    ]

    lower = text.lower()

    for key in keywords:

        if key in lower:

            certs.append(key.title())

    return certs


# ============================================
# PROJECTS
# ============================================

def has_projects(text):

    lower = text.lower()

    if "project" in lower:

        return True

    return False