# 🎯 AI Interview & Resume Preparation Assistant

An AI-powered web application to help students prepare for placements and job interviews.

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.x-red)
![MySQL](https://img.shields.io/badge/MySQL-8.0-orange)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 🚀 Features

- 📄 **Resume Analyzer** — Upload PDF/DOCX resume and get ATS score with suggestions
- ❓ **Interview Question Generator** — AI generated questions for 8 roles and 3 difficulty levels
- 🎤 **Answer Analyzer** — Practice answers and get detailed feedback and score
- 📊 **Skill Gap Detector** — Find missing skills and get course recommendations
- 📈 **Performance Dashboard** — Track your preparation progress with charts
- 🔐 **User Authentication** — Secure login and register with MySQL

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend logic |
| Streamlit | Web framework |
| MySQL | Database |
| PyPDF2 | PDF text extraction |
| python-docx | DOCX text extraction |
| NLTK/spaCy | NLP analysis |

---

## 📁 Project Structure
ai-interview-assistant/
│
├── database/
│   ├── app.py              ← Main Streamlit app
│   └── db_config.py        ← MySQL connection
│
├── modules/
│   ├── resume_analyzer.py  ← Resume analysis logic
│   ├── question_generator.py ← Interview questions
│   ├── speech_analyzer.py  ← Answer analysis
│   └── skill_gap.py        ← Skill gap detection
│
├── uploads/                ← Uploaded resumes
├── static/                 ← CSS files
└── requirements.txt

---

## ⚙️ Installation

### 1. Clone the repository
```bash
git clone https://github.com/meghanabodrapallim-coder/ai-interview-assistant.git
cd ai-interview-assistant
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup MySQL Database
```sql
CREATE DATABASE interview_assistant;
USE interview_assistant;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    password VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE resume_scores (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    score INT,
    feedback TEXT,
    uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

### 5. Run the app
```bash
streamlit run database/app.py
```

---

## 📊 Supported Roles

- 🤖 AI Engineer
- 📊 Data Analyst
- 🌐 Web Developer
- 🔧 Full Stack Developer
- 🔬 Data Scientist
- 🐍 Python Developer
- 🧠 ML Engineer
- ⚙️ DevOps Engineer

---

## 👩‍💻 Developer

**Meghana**
- 🎓 B.Tech AI & Data Science
- 🏫 Aditya College of Engineering, Madanapalle
- 💻 GitHub: [@meghanabodrapallim-coder](https://github.com/meghanabodrapallim-coder)

---

## 📄 License

This project is licensed under the MIT License.