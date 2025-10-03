from flask import Flask, render_template, request
import os
from PyPDF2 import PdfReader

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

skills_keywords = ["python", "java", "c++", "sql", "html", "css", "javascript", "machine learning", "ai", "data"]
education_keywords = ["btech", "mtech", "bachelor", "master", "degree", "engineering", "university", "college"]
experience_keywords = ["internship", "project", "experience", "developer", "engineer", "training"]

def analyze_resume(text):
    text_lower = text.lower()

    found_skills = [kw for kw in skills_keywords if kw in text_lower]
    missing_skills = [kw for kw in skills_keywords if kw not in text_lower]

    found_education = [kw for kw in education_keywords if kw in text_lower]
    missing_education = [kw for kw in education_keywords if kw not in text_lower]

    found_experience = [kw for kw in experience_keywords if kw in text_lower]
    missing_experience = [kw for kw in experience_keywords if kw not in text_lower]

    # Weighted score
    skill_score = int(len(found_skills)/len(skills_keywords)*100) if skills_keywords else 0
    education_score = int(len(found_education)/len(education_keywords)*100) if education_keywords else 0
    experience_score = int(len(found_experience)/len(experience_keywords)*100) if experience_keywords else 0
    overall_score = int((skill_score + education_score + experience_score)/3)

    # Dynamic motivation
    if overall_score >= 70:
        motivation = "Great job! Your resume shows strong preparation. Keep it up."
    elif overall_score >= 40:
        motivation = "Not bad, but there’s room for improvement. Try adding more skills, projects, or education details."
    else:
        motivation = "Your resume needs work. Focus on highlighting your skills, experience, and education clearly."

    return {
        "skills_found": found_skills,
        "skills_missing": missing_skills,
        "education_found": found_education,
        "education_missing": missing_education,
        "experience_found": found_experience,
        "experience_missing": missing_experience,
        "status": f"{overall_score}%",
        "motivation": motivation,
        "score": overall_score
    }

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        file = request.files["file"]
        if file:
            filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
            if not os.path.exists(app.config["UPLOAD_FOLDER"]):
                os.makedirs(app.config["UPLOAD_FOLDER"])
            file.save(filepath)

            text = ""
            if file.filename.endswith(".pdf"):
                reader = PdfReader(filepath)
                for page in reader.pages:
                    text += page.extract_text() or ""
            elif file.filename.endswith(".txt"):
                with open(filepath, "r", encoding="utf-8") as f:
                    text = f.read()

            result = analyze_resume(text)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
