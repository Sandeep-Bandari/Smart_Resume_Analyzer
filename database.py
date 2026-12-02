import pymysql

# ==========================
# DATABASE CONNECTION
# ==========================

def get_connection():
    connection = pymysql.connect(
        host="localhost",
        user="root",
        password="S@ndy1519",
        charset="utf8mb4",
        autocommit=True
    )
    return connection


# ==========================
# CREATE DATABASE
# ==========================

def create_database():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("CREATE DATABASE IF NOT EXISTS smart_resume_analyzer")

    connection.select_db("smart_resume_analyzer")

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS user_data(

        id INT AUTO_INCREMENT PRIMARY KEY,

        name VARCHAR(100),

        email VARCHAR(120),

        phone VARCHAR(30),

        linkedin TEXT,

        github TEXT,

        education TEXT,

        experience VARCHAR(20),

        certifications TEXT,

        projects VARCHAR(20),

        predicted_field VARCHAR(100),

        user_level VARCHAR(50),

        resume_score INT,

        ats_score FLOAT,

        match_score FLOAT,

        skills TEXT,

        missing_skills TEXT,

        resume_pages INT,

        upload_time DATETIME

    )

    """)

    cursor.close()
    connection.close()


# ==========================
# INSERT USER
# ==========================

def insert_user(
        name,
        email,
        phone,
        linkedin,
        github,
        education,
        experience,
        certifications,
        projects,
        predicted_field,
        user_level,
        resume_score,
        ats_score,
        match_score,
        skills,
        missing_skills,
        resume_pages,
        upload_time
):

    connection = get_connection()

    connection.select_db("smart_resume_analyzer")

    cursor = connection.cursor()

    sql = """

    INSERT INTO user_data(

    name,
    email,
    phone,
    linkedin,
    github,
    education,
    experience,
    certifications,
    projects,
    predicted_field,
    user_level,
    resume_score,
    ats_score,
    match_score,
    skills,
    missing_skills,
    resume_pages,
    upload_time

    )

    VALUES(
    %s,%s,%s,%s,%s,%s,%s,%s,%s,
    %s,%s,%s,%s,%s,%s,%s,%s,%s
    )

    """

    cursor.execute(sql, (

        name,
        email,
        phone,
        linkedin,
        github,
        str(education),
        str(experience),
        str(certifications),
        str(projects),
        predicted_field,
        user_level,
        resume_score,
        ats_score,
        match_score,
        str(skills),
        str(missing_skills),
        resume_pages,
        upload_time

    ))

    connection.commit()

    cursor.close()

    connection.close()


# ==========================
# FETCH ALL USERS
# ==========================

def fetch_users():

    connection = get_connection()

    connection.select_db("smart_resume_analyzer")

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM user_data ORDER BY id DESC")

    rows = cursor.fetchall()

    cursor.close()

    connection.close()

    return rows


# ==========================
# TOTAL USERS
# ==========================

def total_users():

    connection = get_connection()

    connection.select_db("smart_resume_analyzer")

    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM user_data")

    count = cursor.fetchone()[0]

    cursor.close()

    connection.close()

    return count