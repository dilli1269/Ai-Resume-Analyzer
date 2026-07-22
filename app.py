from flask import Flask, render_template, request
import os
from PyPDF2 import PdfReader
from analyzer.resume_analyzer import analyze_resume

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Create uploads folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route('/')
def home():
    return render_template("index.html")


@app.route('/analyze', methods=['POST'])
def analyze():

    if 'resume' not in request.files:
        return "No file uploaded"

    file = request.files['resume']

    if file.filename == "":
        return "Please select a PDF file"

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)

    # Read Resume PDF
    reader = PdfReader(filepath)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text

    # Analyze Skills
    found_skills, missing_skills, ats_score = analyze_resume(text)

    # Get Job Description
    job_description = request.form["job_description"]

    # Job Description Matching
    resume_words = set(text.lower().split())
    jd_words = set(job_description.lower().split())

    matched_words = resume_words.intersection(jd_words)

    if len(jd_words) > 0:
        match_score = int((len(matched_words) / len(jd_words)) * 100)
    else:
        match_score = 0

    return render_template(
        "result.html",
        resume_text=text,
        found_skills=found_skills,
        missing_skills=missing_skills,
        ats_score=ats_score,
        match_score=match_score
    )


if __name__ == "__main__":
    app.run(debug=True)