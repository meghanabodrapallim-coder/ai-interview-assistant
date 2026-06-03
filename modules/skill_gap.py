def analyze_skill_gap(user_skills, role):

    # Required skills for each role
    required_skills = {
        "Data Scientist": {
            "skills": ["python", "machine learning", "sql", "statistics", "pandas", "numpy", "scikit-learn", "tensorflow", "data visualization", "deep learning"],
            "courses": {
                "python": "Python for Data Science - Coursera",
                "machine learning": "Machine Learning - Andrew Ng (Coursera)",
                "sql": "SQL for Data Science - Udemy",
                "statistics": "Statistics for Data Science - edX",
                "pandas": "Pandas for Data Analysis - Udemy",
                "numpy": "NumPy Fundamentals - YouTube",
                "scikit-learn": "Scikit-learn ML - Udemy",
                "tensorflow": "TensorFlow Developer Certificate - Coursera",
                "data visualization": "Data Visualization with Python - Coursera",
                "deep learning": "Deep Learning Specialization - Coursera"
            }
        },
        "AI Engineer": {
            "skills": ["python", "tensorflow", "pytorch", "machine learning", "deep learning", "nlp", "opencv", "scikit-learn", "docker", "cloud"],
            "courses": {
                "python": "Python Bootcamp - Udemy",
                "tensorflow": "TensorFlow Developer Certificate - Coursera",
                "pytorch": "PyTorch for Deep Learning - Udemy",
                "machine learning": "Machine Learning - Andrew Ng (Coursera)",
                "deep learning": "Deep Learning Specialization - Coursera",
                "nlp": "NLP with Python - Udemy",
                "opencv": "OpenCV with Python - YouTube",
                "scikit-learn": "Scikit-learn ML - Udemy",
                "docker": "Docker for Beginners - Udemy",
                "cloud": "AWS/GCP for ML - Coursera"
            }
        },
        "Data Analyst": {
            "skills": ["python", "sql", "excel", "tableau", "power bi", "statistics", "pandas", "data visualization", "r", "reporting"],
            "courses": {
                "python": "Python for Data Analysis - Coursera",
                "sql": "SQL Bootcamp - Udemy",
                "excel": "Excel for Data Analysis - Udemy",
                "tableau": "Tableau Training - Tableau Official",
                "power bi": "Power BI - Microsoft Learn",
                "statistics": "Statistics Fundamentals - Khan Academy",
                "pandas": "Pandas Tutorial - YouTube",
                "data visualization": "Data Visualization - Coursera",
                "r": "R Programming - Coursera",
                "reporting": "Business Reporting - LinkedIn Learning"
            }
        },
        "Web Developer": {
            "skills": ["html", "css", "javascript", "react", "nodejs", "sql", "git", "bootstrap", "rest api", "typescript"],
            "courses": {
                "html": "HTML & CSS Full Course - YouTube",
                "css": "CSS Flexbox & Grid - Udemy",
                "javascript": "JavaScript Bootcamp - Udemy",
                "react": "React Complete Guide - Udemy",
                "nodejs": "Node.js Complete Guide - Udemy",
                "sql": "SQL for Web Developers - Udemy",
                "git": "Git & GitHub - YouTube",
                "bootstrap": "Bootstrap 5 Tutorial - YouTube",
                "rest api": "REST API Design - Udemy",
                "typescript": "TypeScript Bootcamp - Udemy"
            }
        },
        "Full Stack Developer": {
            "skills": ["html", "css", "javascript", "react", "nodejs", "python", "sql", "git", "rest api", "docker"],
            "courses": {
                "html": "HTML Full Course - YouTube",
                "css": "CSS Complete Guide - Udemy",
                "javascript": "JavaScript Complete Guide - Udemy",
                "react": "React Complete Guide - Udemy",
                "nodejs": "Node.js Complete Guide - Udemy",
                "python": "Python Bootcamp - Udemy",
                "sql": "SQL Complete Course - Udemy",
                "git": "Git & GitHub - YouTube",
                "rest api": "REST API with Node.js - Udemy",
                "docker": "Docker for Beginners - Udemy"
            }
        }
    }

    # Clean user skills
    user_skills_lower = [s.strip().lower() for s in user_skills]

    # Get role data
    role_data = required_skills.get(role, {})
    required = role_data.get("skills", [])
    courses = role_data.get("courses", {})

    # Find matching and missing skills
    matched = [s for s in required if s in user_skills_lower]
    missing = [s for s in required if s not in user_skills_lower]

    # Get courses for missing skills
    recommended_courses = []
    for skill in missing:
        if skill in courses:
            recommended_courses.append({
                "skill": skill,
                "course": courses[skill]
            })

    # Calculate match percentage
    if required:
        match_percentage = int((len(matched) / len(required)) * 100)
    else:
        match_percentage = 0

    return matched, missing, recommended_courses, match_percentage