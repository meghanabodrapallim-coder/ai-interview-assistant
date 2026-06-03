import PyPDF2
import docx

def extract_text_from_pdf(file):
    text = ""
    reader = PyPDF2.PdfReader(file)
    for page in reader.pages:
        text += page.extract_text()
    return text

def extract_text_from_docx(file):
    doc = docx.Document(file)
    text = ""
    for para in doc.paragraphs:
        text += para.text + "\n"
    return text

def analyze_resume(text, role):
    score = 0
    suggestions = []
    found_skills = []

    role_skills = {
        "Data Analyst": ["python", "sql", "excel", "tableau", "power bi", "statistics", "pandas", "numpy"],
        "AI Engineer": ["python", "tensorflow", "pytorch", "machine learning", "deep learning", "nlp", "opencv"],
        "Web Developer": ["html", "css", "javascript", "react", "nodejs", "sql", "git", "bootstrap"],
        "Full Stack Developer": ["html", "css", "javascript", "react", "nodejs", "python", "sql", "git"],
        "Data Scientist": ["python", "machine learning", "sql", "statistics", "pandas", "numpy", "scikit-learn"]
    }

    text_lower = text.lower()
    skills = role_skills.get(role, [])

    for skill in skills:
        if skill in text_lower:
            found_skills.append(skill)
            score += 10

    if "education" in text_lower:
        score += 10
    else:
        suggestions.append("Add Education section")

    if "experience" in text_lower or "project" in text_lower:
        score += 10
    else:
        suggestions.append("Add Experience or Projects section")

    if "github" in text_lower or "linkedin" in text_lower:
        score += 10
    else:
        suggestions.append("Add GitHub and LinkedIn links")

    if "@" in text_lower:
        score += 5
    else:
        suggestions.append("Add email address")

    score = min(score, 100)
    missing = [s for s in skills if s not in found_skills]
    if missing:
        suggestions.append(f"Add these skills: {', '.join(missing)}")
    if not suggestions:
        suggestions.append("Your resume looks great!")

    return score, found_skills, missing, suggestions