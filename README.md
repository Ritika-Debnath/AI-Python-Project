# 🚀 AI Career Copilot — Resume Analyzer

An AI-powered web application that analyzes resumes against a target job role, identifies skill gaps, generates a personalized learning roadmap, and prepares you for interviews using Google Gemini.

---

## ✨ Features

- 🔐 **User Authentication** — Secure Signup, Login, and Session management.
- 📄 **Flexible Resume Input** — Paste resume text directly or upload `.pdf` / `.docx` files.
- 🎯 **Role-Targeted Analysis** — Analyzes skills specifically relevant to your chosen target role.
- 🧠 **AI-Powered Insights (Google Gemini)**:
  - Existing relevant skills
  - Missing skills / skill gaps
  - Step-by-step learning roadmap
  - Expected interview questions
- 💾 **Analysis History** — Saves all reports to TiDB (MySQL-compatible) so you can revisit past analyses.
- 🎨 **Modern Responsive UI** — Clean, professional interface built with custom CSS and Jinja2 templates.

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Backend** | Python, Flask |
| **AI / LLM** | Google Gemini API (`google-genai`) |
| **Database** | TiDB Cloud (MySQL) + SQLAlchemy ORM |
| **File Parsing** | PyPDF2 (PDF), python-docx (DOCX) |
| **Frontend** | HTML5, Jinja2 Templates, Custom CSS |
| **Config & Tools** | python-dotenv, uv / pip |

---

## 📁 Project Structure

```text
AI_resume_analyzer/
├── static/
│   └── style.css              # Modern UI styling
├── templates/
│   ├── base.html              # Base layout & navigation
│   ├── login.html             # Login page
│   ├── signup.html            # Registration page
│   ├── dashboard.html         # Resume upload & analysis workspace
│   └── history.html           # Saved analysis reports
├── ai.py                      # Gemini API integration & prompt logic
├── app.py                     # Flask routes & application logic
├── db.py                      # SQLAlchemy engine & TiDB connection
├── tables.py                  # Database models (User, Report)
├── isrgrootx1.pem             # SSL CA certificate for TiDB Cloud
├── .env.example               # Environment variables template
├── .gitignore
├── requirements.txt
└── README.md
```
## 🧭 How It Works
1. **Sign up / Log in** to your account.
2. On the **Dashboard**, paste your resume text or upload a `.pdf / .docx` file.
3. Enter your **Target Role** (e.g., Backend Engineer, ML Engineer, Data Scientist).
4. Click **Analyze Resume**.
5. Gemini evaluates your resume and returns:
  -✅ Existing relevant skills
  -⚠️ Missing skills
  -🗺️ Step-by-step learning roadmap
  -❓ Expected interview questions
6. The report is saved to the database and accessible anytime under History.

