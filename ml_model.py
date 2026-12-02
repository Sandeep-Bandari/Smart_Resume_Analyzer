# ============================================
# SMART RESUME ANALYZER
# Machine Learning Module
# Part 1
# ============================================

import spacy

from spacy.matcher import PhraseMatcher

from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.linear_model import LogisticRegression

from sklearn.model_selection import train_test_split

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report
)

from sklearn.metrics.pairwise import cosine_similarity

from skills_data import skills_list


# ============================================
# LOAD SPACY MODEL
# ============================================

nlp = spacy.load("en_core_web_sm")

matcher = PhraseMatcher(nlp.vocab)

patterns = [nlp.make_doc(skill.lower()) for skill in skills_list]

matcher.add("SKILLS", patterns)


# ============================================
# TRAINING DATA
# ============================================

train_data = [

# -----------------------------
# DATA SCIENCE
# -----------------------------

"python pandas numpy matplotlib seaborn machine learning statistics",

"python numpy pandas tensorflow keras deep learning",

"data science machine learning artificial intelligence python",

"python sklearn pandas data visualization",

"machine learning regression classification clustering",

"deep learning cnn rnn tensorflow keras",

"statistics probability python numpy pandas",

"business intelligence power bi tableau sql",

"predictive analytics data mining python",

"python data analysis pandas numpy matplotlib",

"python machine learning feature engineering",

"python tensorflow neural network",

"artificial intelligence deep learning python",

"python pandas statistics visualization",

"data science python sklearn",

"machine learning python pandas",

"python numpy data preprocessing",

"python seaborn matplotlib pandas",

"deep learning keras tensorflow",

"python predictive analytics",

# -----------------------------
# WEB DEVELOPMENT
# -----------------------------

"html css javascript react node express",

"react javascript html css bootstrap",

"frontend html css javascript",

"backend node express mongodb",

"full stack react node mongodb",

"html css bootstrap responsive",

"javascript react api",

"node express mysql",

"react html css",

"frontend web development",

"backend web application",

"rest api node js",

"javascript frontend bootstrap",

"html css responsive design",

"react hooks javascript",

"node js mongodb express",

"full stack web development",

"react redux html css",

"api development node",

"javascript web developer",

# -----------------------------
# DATABASE
# -----------------------------

"mysql sql joins procedures triggers",

"oracle sql database",

"database normalization sql",

"sql server mysql",

"database administrator sql",

"mysql indexing views",

"oracle plsql",

"database design er diagram",

"stored procedure sql",

"sql queries joins",

"database management mysql",

"mysql performance tuning",

"oracle database",

"sql developer",

"database transactions",

# -----------------------------
# ANDROID
# -----------------------------

"kotlin android studio xml",

"android java kotlin",

"android app development",

"android sdk kotlin",

"mobile app kotlin",

"android studio firebase",

"java android xml",

"android rest api",

"android development java",

"kotlin mobile development",

# -----------------------------
# IOS
# -----------------------------

"swift xcode ios",

"swift ui ios",

"ios app development",

"swift objective c",

"apple ios development",

"swift xcode interface builder",

"ios mobile application",

"swift programming",

"ios developer swift",

"ios app xcode",

# -----------------------------
# PYTHON DEVELOPER
# -----------------------------

"python flask django mysql",

"python api development",

"python automation",

"python scripting",

"python backend development",

"django web application",

"flask rest api",

"python software development",

"python oop",

"python developer mysql",

# -----------------------------
# JAVA DEVELOPER
# -----------------------------

"java spring boot mysql",

"java jdbc servlet",

"java oop collections",

"java backend spring",

"java rest api",

"java hibernate",

"spring boot application",

"java enterprise",

"core java advanced java",

"java developer",

# -----------------------------
# SAP BTP
# -----------------------------

"sap btp cloud integration cpi",

"sap integration suite",

"sap btp api management",

"sap cpi cloud integration",

"sap btp odata",

"sap rest soap",

"sap idoc rfc",

"sap xml json",

"sap integration developer",

"sap btp developer"

]


# ============================================
# LABELS
# ============================================

train_labels = (

["Data Science"] * 20 +

["Web Development"] * 20 +

["Database Developer"] * 15 +

["Android Developer"] * 10 +

["iOS Developer"] * 10 +

["Python Developer"] * 10 +

["Java Developer"] * 10 +

["SAP BTP Integration Developer"] * 10

)

# ============================================
# VECTORIZATION
# ============================================

vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(train_data)

y = train_labels


# ============================================
# TRAIN TEST SPLIT
# ============================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# ============================================
# TRAIN MODEL
# ============================================

model = LogisticRegression(
    max_iter=1000,
    random_state=42
)

model.fit(X_train, y_train)


# ============================================
# MODEL PREDICTION
# ============================================

y_pred = model.predict(X_test)


# ============================================
# MODEL EVALUATION
# ============================================

accuracy = accuracy_score(y_test, y_pred)


precision = precision_score(
    y_test,
    y_pred,
    average="weighted",
    zero_division=0
)

recall = recall_score(
    y_test,
    y_pred,
    average="weighted",
    zero_division=0
)

f1 = f1_score(
    y_test,
    y_pred,
    average="weighted",
    zero_division=0
)

report = classification_report(
    y_test,
    y_pred,
    zero_division=0
)


# ============================================
# DOMAIN PREDICTION
# ============================================

def predict_domain(resume_text):

    vector = vectorizer.transform([resume_text])

    prediction = model.predict(vector)

    return prediction[0]


# ============================================
# JOB DESCRIPTION MATCHING
# ============================================

# ============================================
# IMPROVED JOB MATCH
# ============================================

def calculate_job_match(resume_text, jd_text):

    resume_skills = {
        skill.lower().strip()
        for skill in extract_skills(resume_text)
    }

    jd_skills = {
        skill.lower().strip()
        for skill in extract_skills(jd_text)
    }

    if len(jd_skills) == 0:
        return 0

    matched = resume_skills.intersection(jd_skills)

    score = (len(matched) / len(jd_skills)) * 100

    return round(score, 2)


# ==========================================
# MATCHED SKILLS
# ==========================================

def get_matched_skills(resume_text, jd_text):

    resume_skills = {
        skill.lower().strip()
        for skill in extract_skills(resume_text)
    }

    jd_skills = {
        skill.lower().strip()
        for skill in extract_skills(jd_text)
    }

    matched = []

    for skill in jd_skills:

        if skill in resume_skills:
            matched.append(skill.title())

    return sorted(matched)





# ============================================
# MODEL METRICS
# ============================================

def get_model_metrics():

    return {

        "Accuracy": round(accuracy * 100, 2),

        "Precision": round(precision * 100, 2),

        "Recall": round(recall * 100, 2),

        "F1 Score": round(f1 * 100, 2)

    }


# ============================================
# CLASSIFICATION REPORT
# ============================================

def get_classification_report():

    return report

# ============================================
# SKILL EXTRACTION
# ============================================
def extract_skills(resume_text):

    doc = nlp(resume_text.lower())

    matches = matcher(doc)

    found_skills = set()

    for match_id, start, end in matches:

        skill = doc[start:end].text.strip()

        # Normalize common variations
        skill = skill.replace("Vs Code", "Visual Studio Code")
        skill = skill.replace("Mysql", "MySQL")
        skill = skill.replace("Sql", "SQL")
        skill = skill.replace("Javascript", "JavaScript")
        skill = skill.replace("Node.Js", "Node.js")
        skill = skill.replace("Github", "GitHub")
        skill = skill.replace("Opencv", "OpenCV")
        skill = skill.replace("Numpy", "NumPy")
        skill = skill.replace("Scikit Learn", "Scikit-learn")
        skill = skill.replace("Rest Api", "REST API")

        found_skills.add(skill)

    return sorted(found_skills)


# ============================================
# MISSING SKILLS
# ============================================

def get_missing_skills(resume_skills, predicted_domain):

    domain_skills = {

        "Data Science": [
            "Python","Pandas","NumPy","Machine Learning",
            "Statistics","Scikit-learn","TensorFlow"
        ],

        "Web Development":[
            "HTML","CSS","JavaScript",
            "React","Node.js","Bootstrap"
        ],

        "Database Developer":[
            "SQL","MySQL","Oracle",
            "Database Management"
        ],

        "Android Developer":[
            "Java","Kotlin","Android"
        ],

        "iOS Developer":[
            "Swift","iOS"
        ],

        "Python Developer":[
            "Python","Flask","Django",
            "MySQL"
        ],

        "Java Developer":[
            "Java","Spring",
            "MySQL"
        ],

        "SAP BTP Integration Developer":[
            "SAP BTP","Cloud Integration",
            "REST","SOAP",
            "OData","RFC",
            "IDoc","XML","JSON"
        ]

    }

    required = domain_skills.get(predicted_domain, [])

    resume_lower = {
        skill.lower().strip()
        for skill in resume_skills
    }

    missing = []

    for skill in required:

        if skill.lower().strip() not in resume_lower:
            missing.append(skill)

    return missing

# ============================================
# EXPERIENCE LEVEL
# ============================================

def get_user_level(page_count):

    if page_count <= 1:

        return "Fresher"

    elif page_count == 2:

        return "Intermediate"

    else:

        return "Experienced"

# ==========================================
# ATS SCORE CALCULATION
# ==========================================

def calculate_ats_score(
        resume_text,
        skills,
        education,
        experience,
        linkedin,
        github,
        projects,
        certificates,
        job_description
):

    score = 0

    text = resume_text.lower()

    # ---------------------------
    # Contact Information (15)
    # ---------------------------

    if "@" in text:
        score += 5

    if "+91" in text or re.search(r"\d{10}", text):
        score += 5

    if linkedin != "Not Found":
        score += 5

    # ---------------------------
    # Education (15)
    # ---------------------------

    if len(education) > 0:
        score += 15

    # ---------------------------
    # Skills (20)
    # ---------------------------

    score += min(len(skills) * 2, 20)

    # ---------------------------
    # Projects (15)
    # ---------------------------

    if projects:
        score += 15

    # ---------------------------
    # Certificates (10)
    # ---------------------------

    if certificates:
        score += 10

    # ---------------------------
    # Experience (10)
    # ---------------------------

    if experience:
        score += 10

    # ---------------------------
    # Job Description Keywords (15)
    # ---------------------------

    match = calculate_job_match(
        resume_text,
        job_description
    )

    score += (match * 15) / 100

    return min(round(score),100)


# ============================================
# RESUME SCORE
# ============================================

def calculate_resume_score(
        resume_text,
        skills,
        match_score
):

    score = 0

    text = resume_text.lower()

    if "objective" in text:
        score += 5

    if "education" in text:
        score += 10

    if "skills" in text:
        score += 10

    if "project" in text:
        score += 15

    if "internship" in text:
        score += 10

    if "experience" in text:
        score += 10

    if "achievement" in text:
        score += 10

    score += min(len(skills)*2,20)

    score += match_score*0.2

    return int(min(score,100))

# ==========================================
# RESUME STRENGTH
# ==========================================

def resume_strength(score):

    if score >= 90:
        return "⭐⭐⭐⭐⭐ Excellent"

    elif score >= 80:
        return "⭐⭐⭐⭐ Very Strong"

    elif score >= 70:
        return "⭐⭐⭐ Good"

    elif score >= 60:
        return "⭐⭐ Average"

    else:
        return "⭐ Needs Improvement"

# ==========================================
# HIRING RECOMMENDATION
# ==========================================

def hiring_recommendation(
        resume_score,
        ats_score,
        match_score
):

    overall = (
        resume_score +
        ats_score +
        match_score
    ) / 3

    if overall >= 85:

        return (
            "🟢 Highly Recommended",
            "Candidate has an excellent profile."
        )

    elif overall >= 70:

        return (
            "🟡 Recommended",
            "Candidate has a good profile."
        )

    elif overall >= 55:

        return (
            "🟠 Consider",
            "Candidate needs some improvements."
        )

    else:

        return (
            "🔴 Not Recommended",
            "Resume needs significant improvement."
        )


# ============================================
# IMPROVEMENT TIPS
# ============================================

def resume_tips(score):

    tips=[]

    if score<40:

        tips.extend([

            "Add Projects",

            "Add Technical Skills",

            "Add Internship",

            "Improve Resume Formatting"

        ])

    elif score<70:

        tips.extend([

            "Add Certifications",

            "Increase Technical Skills",

            "Improve Project Description"

        ])

    else:

        tips.extend([

            "Resume looks professional.",

            "Keep updating with latest skills."

        ])

    return tips