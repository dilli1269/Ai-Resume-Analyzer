skills = [
    "Python",
    "Java",
    "C",
    "C++",
    "SQL",
    "HTML",
    "CSS",
    "JavaScript",
    "Flask",
    "Django",
    "Machine Learning",
    "Deep Learning",
    "Git",
    "GitHub",
    "Pandas",
    "NumPy",
    "Scikit-learn"
]

def analyze_resume(text):
    found_skills = []

    for skill in skills:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    ats_score = len(found_skills) * 5

    if ats_score > 100:
        ats_score = 100

    missing_skills = []

    for skill in skills:
        if skill not in found_skills:
            missing_skills.append(skill)

    return found_skills, missing_skills, ats_score