from flask import Flask, render_template, request, session, send_file
from werkzeug.utils import secure_filename
import pymupdf
import os
import re
import io

app = Flask(__name__)

app.secret_key = "careercompass_dev_key"

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# SKILLS LIST
SKILLS = [
    "Python", "Java", "C", "C++", "SQL",
    "HTML", "CSS", "JavaScript",
    "Machine Learning", "Deep Learning",
    "Data Science", "Pandas", "NumPy",
    "Scikit-learn", "Flask",
    "Data Analysis", "Power BI",
    "Excel", "Communication",
    "Problem Solving", "Statistics"
]


# CAREER REQUIREMENTS
CAREER_SKILLS = {
    "Data Scientist": [
        "Python", "SQL", "Machine Learning",
        "Statistics", "Pandas", "NumPy",
        "Data Science", "Data Analysis"
    ],

    "Data Analyst": [
        "Python", "SQL", "Excel",
        "Power BI", "Data Analysis",
        "Statistics", "Communication"
    ],

    "Machine Learning Engineer": [
        "Python", "Machine Learning",
        "Deep Learning", "NumPy",
        "Pandas", "Scikit-learn"
    ],

    "Web Developer": [
        "HTML", "CSS", "JavaScript",
        "Python", "Flask", "SQL"
    ]
}


# LEARNING RESOURCES
LEARNING_RESOURCES = {
    "Python": "https://www.w3schools.com/python/",
    "SQL": "https://www.w3schools.com/sql/",
    "Machine Learning": "https://www.coursera.org/learn/machine-learning",
    "Deep Learning": "https://www.tensorflow.org/tutorials",
    "HTML": "https://www.w3schools.com/html/",
    "CSS": "https://www.w3schools.com/css/",
    "JavaScript": "https://www.w3schools.com/js/",
    "Pandas": "https://pandas.pydata.org/docs/",
    "NumPy": "https://numpy.org/learn/",
    "Data Science": "https://www.kaggle.com/learn",
    "Data Analysis": "https://www.kaggle.com/learn",
    "Power BI": "https://learn.microsoft.com/en-us/training/powerplatform/power-bi/",
    "Excel": "https://support.microsoft.com/excel",
    "Statistics": "https://www.khanacademy.org/math/statistics-probability"
}


# EXTRACT SKILLS FROM RESUME
def extract_skills(text):

    found_skills = []

    sorted_skills = sorted(
        SKILLS,
        key=len,
        reverse=True
    )

    for skill in sorted_skills:

        if skill == "C":
            pattern = r"(?<![A-Za-z0-9])C(?![A-Za-z0-9+#])"

        else:
            pattern = (
                r"(?<![A-Za-z0-9])"
                + re.escape(skill)
                + r"(?![A-Za-z0-9])"
            )

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills
# RESUME SCORE CALCULATION
def calculate_resume_analysis(resume_text, skills):

    text = resume_text.lower()

    # 1. Skills score (40 marks)
    skills_score = round(
        min(len(skills) / 8, 1) * 40
    )

    # 2. Resume sections score (40 marks)
    sections = [
        "education",
        "experience",
        "projects",
        "certifications",
        "skills"
    ]

    sections_found = [
        section for section in sections
        if re.search(
            r"\b" + re.escape(section) + r"\b",
            text
        )
    ]

    sections_score = len(sections_found) * 8

    # 3. Contact information score (10 marks)
    email_found = bool(
        re.search(
            r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
            resume_text
        )
    )

    phone_found = bool(
        re.search(
            r"\b\d{10}\b",
            resume_text
        )
    )

    contact_score = (
        (5 if email_found else 0) +
        (5 if phone_found else 0)
    )

    # 4. Content completeness score (10 marks)
    content_score = 10 if len(resume_text.split()) >= 100 else 5 if len(resume_text.split()) >= 50 else 0

    total_score = (
        skills_score +
        sections_score +
        contact_score +
        content_score
    )

    # Improvement suggestions
    suggestions = []

    if len(skills) < 5:
        suggestions.append(
            "Add more relevant technical skills that you genuinely have."
        )

    missing_sections = [
        section.title()
        for section in sections
        if section not in sections_found
    ]

    for section in missing_sections:
        suggestions.append(
            "Consider adding a " + section + " section."
        )

    if not email_found:
        suggestions.append(
            "Add a professional email address."
        )

    if not phone_found:
        suggestions.append(
            "Add a contact phone number."
        )

    if content_score < 10:
        suggestions.append(
            "Add more relevant details about your education, projects and experience."
        )

    if not suggestions:
        suggestions.append(
            "Your resume contains the main sections checked. Keep your information accurate and up to date."
        )

    return {
        "total_score": total_score,
        "skills_score": skills_score,
        "sections_score": sections_score,
        "contact_score": contact_score,
        "content_score": content_score,
        "sections_found": [
            section.title() for section in sections_found
        ],
        "suggestions": suggestions
    }

# HOME PAGE
@app.route("/")
def home():

    return render_template("index.html")


# RESUME UPLOAD
@app.route("/upload", methods=["POST"])
def upload_resume():

    if "resume" not in request.files:
        return render_template(
            "index.html",
            message="Please select a PDF."
        )

    file = request.files["resume"]

    if file.filename == "":
        return render_template(
            "index.html",
            message="No file selected."
        )

    if not file.filename.lower().endswith(".pdf"):
        return render_template(
            "index.html",
            message="Upload PDF files only."
        )

    filename = secure_filename(file.filename)

    if not filename:
        return render_template(
            "index.html",
            message="Invalid filename."
        )

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        filename
    )

    try:

        file.save(filepath)

        with pymupdf.open(filepath) as document:
            resume_text = "\n".join(
                page.get_text() for page in document
            )

        if not resume_text.strip():
            return render_template(
                "index.html",
                message="No readable text found in this PDF."
            )

        skills = extract_skills(resume_text)

        session["resume_skills"] = skills

        analysis = calculate_resume_analysis(
        resume_text,
        skills
        )

        session["resume_analysis"] = analysis

        return render_template(
            "index.html",
            message="Resume analyzed successfully!",
            skills=skills
        )

    except Exception:

        return render_template(
            "index.html",
            message="Could not read this PDF. Try another file."
        )


# SKILL GAP ANALYSIS
@app.route("/skill-gap", methods=["GET", "POST"])
def skill_gap():

    resume_skills = session.get("resume_skills", [])

    if not resume_skills:
        return render_template(
            "skill_gap.html",
            message="Please upload your resume first."
        )

    if request.method == "POST":

        career = request.form.get("career")

        required_skills = CAREER_SKILLS.get(career)

        if required_skills is None:
            return render_template(
                "skill_gap.html",
                message="Please select a valid career.",
                careers=list(CAREER_SKILLS.keys())
            )

        matched = [
            skill for skill in required_skills
            if skill.lower() in
            [s.lower() for s in resume_skills]
        ]

        missing = [
            skill for skill in required_skills
            if skill.lower() not in
            [s.lower() for s in resume_skills]
        ]

        percentage = round(
            len(matched) / len(required_skills) * 100
        )

        return render_template(
            "skill_gap.html",
            career=career,
            matched=matched,
            missing=missing,
            percentage=percentage
        )

    return render_template(
        "skill_gap.html",
        careers=list(CAREER_SKILLS.keys())
    )


# CAREER RECOMMENDATIONS
@app.route("/career-recommendations")
def career_recommendations():

    resume_skills = session.get("resume_skills", [])

    if not resume_skills:
        return render_template(
            "career_recommendations.html",
            message="Please upload your resume first."
        )

    recommendations = []

    for career, required_skills in CAREER_SKILLS.items():

        matched = [
            skill for skill in required_skills
            if skill.lower() in
            [s.lower() for s in resume_skills]
        ]

        percentage = round(
            len(matched) / len(required_skills) * 100
        )

        recommendations.append({
            "career": career,
            "percentage": percentage,
            "matched": matched
        })

    recommendations.sort(
        key=lambda x: x["percentage"],
        reverse=True
    )

    return render_template(
        "career_recommendations.html",
        recommendations=recommendations
    )


# LEARNING ROADMAP
@app.route("/learning-roadmap", methods=["GET", "POST"])
def learning_roadmap():

    resume_skills = session.get("resume_skills", [])

    if not resume_skills:
        return render_template(
            "learning_roadmap.html",
            message="Please upload your resume first.",
            careers=list(CAREER_SKILLS.keys())
        )

    learning_topics = {
        "Python": {
            "topic": "Python Programming",
            "activity": "Practice Python programs and solve coding problems."
        },

        "SQL": {
            "topic": "Database Management and SQL",
            "activity": "Practice SQL queries and database operations."
        },

        "Machine Learning": {
            "topic": "Machine Learning Fundamentals",
            "activity": "Learn regression, classification and clustering."
        },

        "Statistics": {
            "topic": "Statistics for Data Science",
            "activity": "Practice probability and statistical analysis."
        },

        "Pandas": {
            "topic": "Data Analysis using Pandas",
            "activity": "Practice working with DataFrames."
        },

        "NumPy": {
            "topic": "Numerical Computing with NumPy",
            "activity": "Practice arrays and mathematical operations."
        },

        "Data Science": {
            "topic": "Introduction to Data Science",
            "activity": "Learn data collection, cleaning and analysis."
        },

        "Data Analysis": {
            "topic": "Exploratory Data Analysis",
            "activity": "Analyze datasets and create reports."
        },

        "Excel": {
            "topic": "Advanced Excel",
            "activity": "Practice formulas, charts and pivot tables."
        },

        "Power BI": {
            "topic": "Power BI Dashboard Development",
            "activity": "Create interactive dashboards."
        },

        "Communication": {
            "topic": "Communication Skills",
            "activity": "Practice presentations and technical explanations."
        },

        "Deep Learning": {
            "topic": "Deep Learning Fundamentals",
            "activity": "Study neural networks and basic deep learning concepts."
        },

        "Scikit-learn": {
            "topic": "Machine Learning with Scikit-learn",
            "activity": "Build and evaluate simple ML models."
        },

        "HTML": {
            "topic": "HTML Web Development",
            "activity": "Create web pages using HTML."
        },

        "CSS": {
            "topic": "CSS Styling",
            "activity": "Practice layouts, colors and responsive design."
        },

        "JavaScript": {
            "topic": "JavaScript Programming",
            "activity": "Build interactive web pages."
        },

        "Flask": {
            "topic": "Flask Web Development",
            "activity": "Build simple Python web applications."
        }
    }

    if request.method == "POST":

        career = request.form.get("career")

        required_skills = CAREER_SKILLS.get(career)

        if required_skills is None:
            return render_template(
                "learning_roadmap.html",
                message="Please select a valid career.",
                careers=list(CAREER_SKILLS.keys())
            )

        roadmap = []

        for skill in required_skills:

            if skill.lower() not in [
                s.lower() for s in resume_skills
            ]:

                details = learning_topics.get(skill)

                if details:

                    roadmap.append({
                        "skill": skill,
                        "topic": details["topic"],
                        "activity": details["activity"],
                        "resource": LEARNING_RESOURCES.get(
                            skill,
                            "https://www.kaggle.com/learn"
                        )
                    })

        return render_template(
            "learning_roadmap.html",
            careers=list(CAREER_SKILLS.keys()),
            roadmap=roadmap,
            selected_career=career
        )

    return render_template(
        "learning_roadmap.html",
        careers=list(CAREER_SKILLS.keys())
    )


# USER PROFILE
@app.route("/profile")
def profile():

    resume_skills = session.get("resume_skills", [])

    recommendations = []

    for career, required_skills in CAREER_SKILLS.items():

        matched = [
            skill for skill in required_skills
            if skill.lower() in
            [s.lower() for s in resume_skills]
        ]

        percentage = round(
            len(matched) / len(required_skills) * 100
        )

        recommendations.append({
            "career": career,
            "percentage": percentage,
            "matched": matched
        })

    recommendations.sort(
        key=lambda x: x["percentage"],
        reverse=True
    )

    best_career = recommendations[0] if resume_skills else None

    return render_template(
        "profile.html",
        resume_skills=resume_skills,
        total_skills=len(resume_skills),
        best_career=best_career
    )


# DASHBOARD
@app.route("/dashboard")
def dashboard():

    resume_skills = session.get("resume_skills", [])

    recommendations = []

    for career, required_skills in CAREER_SKILLS.items():

        matched = [
            skill for skill in required_skills
            if skill.lower() in
            [s.lower() for s in resume_skills]
        ]

        missing = [
            skill for skill in required_skills
            if skill.lower() not in
            [s.lower() for s in resume_skills]
        ]

        percentage = round(
            len(matched) / len(required_skills) * 100
        )

        recommendations.append({
            "career": career,
            "percentage": percentage,
            "matched": matched,
            "missing": missing
        })

    recommendations.sort(
        key=lambda x: x["percentage"],
        reverse=True
    )

    best_career = recommendations[0] if resume_skills else None

    career_labels = [
        item["career"] for item in recommendations
    ]

    career_percentages = [
        item["percentage"] for item in recommendations
    ]

    # RESUME ANALYSIS STATISTICS
    total_required = sum(
        len(skills)
        for skills in CAREER_SKILLS.values()
    )

    total_matched = sum(
        len(item["matched"])
        for item in recommendations
    )

    total_missing = total_required - total_matched

    readiness = round(
        (total_matched / total_required) * 100
    ) if total_required else 0

    return render_template(
        "dashboard.html",

        total_skills=len(resume_skills),

        total_careers=len(CAREER_SKILLS),

        best_career=best_career,

        career_labels=career_labels,

        career_percentages=career_percentages,

        total_matched=total_matched,

        total_missing=total_missing,

        readiness=readiness
    )
# RESUME SCORE AND ANALYSIS
@app.route("/resume-score")
def resume_score():

    analysis = session.get("resume_analysis")

    if not analysis:
        return render_template(
            "resume_score.html",
            message="Please upload your resume first."
        )

    return render_template(
        "resume_score.html",
        analysis=analysis
    )

# DOWNLOAD RESUME ANALYSIS REPORT
@app.route("/download-report")
def download_report():

    resume_skills = session.get("resume_skills", [])

    report = "CAREERCOMPASS AI - RESUME ANALYSIS REPORT\n"
    report += "=" * 45 + "\n\n"

    report += "TOTAL SKILLS FOUND: " + str(len(resume_skills)) + "\n\n"

    report += "SKILLS FOUND IN RESUME:\n"

    for skill in resume_skills:
        report += "- " + skill + "\n"

    report += "\nCAREER RECOMMENDATIONS:\n"

    recommendations = []

    for career, required_skills in CAREER_SKILLS.items():

        matched = [
            skill for skill in required_skills
            if skill.lower() in
            [s.lower() for s in resume_skills]
        ]

        missing = [
            skill for skill in required_skills
            if skill.lower() not in
            [s.lower() for s in resume_skills]
        ]

        percentage = round(
            len(matched) / len(required_skills) * 100
        )

        recommendations.append({
            "career": career,
            "percentage": percentage,
            "matched": matched,
            "missing": missing
        })

    recommendations.sort(
        key=lambda x: x["percentage"],
        reverse=True
    )

    for item in recommendations:

        report += "\nCareer: " + item["career"] + "\n"

        report += "Match: " + str(item["percentage"]) + "%\n"

        report += "Matched Skills: " + ", ".join(item["matched"]) + "\n"

        report += "Missing Skills: " + ", ".join(item["missing"]) + "\n"

    report_file = io.BytesIO(
        report.encode("utf-8")
    )

    return send_file(
        report_file,
        as_attachment=True,
        download_name="CareerCompass_Full_Report.txt",
        mimetype="text/plain"
    )


# RUN APPLICATION
if __name__ == "__main__":
    app.run(debug=True)