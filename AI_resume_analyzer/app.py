from flask import Flask, render_template, request, redirect, session
from db import Base, engine, SessionLocal
import tables  # import the two tabels from `tables.py`
from ai import analyze_resume
import PyPDF2
import docx
import json
import io

app = Flask(__name__)
app.secret_key = "secret1234"

Base.metadata.create_all(bind = engine)

# ----- HOME -----:
@app.route('/')
def home():
    if "user" in session:
        return redirect("/dashboard")
    return redirect("/login")

# ----- SIGNUP-----:
@app.route("/signup", methods = ["POST", "GET"])
def signup():
    db = SessionLocal()

    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        existing_user = db.query(tables.User).filter_by(email = email).first()
        if existing_user:
            return "User Already Exists"

        user = tables.User(email = email, password = password)
        db.add(user)
        db.commit()
        return redirect("/login")

    
    return render_template("signup.html")


# ----- LOGIN -----:
@app.route("/login", methods = ["POST", "GET"])
def login():
    db = SessionLocal()
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        user = db.query(tables.User).filter_by(email = email, password = password).first()

        if user :
            session["user"] = user.email
            return redirect("/dashboard")
        else:
            return "Invalid Credentials"
    
    return render_template("/login.html")


# ----- DASHBOARD -----:
@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    if 'user' not in session:
        return redirect('/login')

    result = None
    if request.method == 'POST':
        role = request.form.get('role', '').strip()
        resume_text = request.form.get('resume', '')
        file = request.files.get('file')

        if file and file.filename != '':
            filename = file.filename.lower()
            file_bytes = file.read()

            if filename.endswith('.pdf'):
                try:
                    pdf_reader = PyPDF2.PdfReader(io.BytesIO(file_bytes))
                    for page in pdf_reader.pages:
                        resume_text += page.extract_text() or ''
                except Exception as e:
                    result = {"error": f"PDF parse error: {e}"}

            elif filename.endswith('.docx'):
                try:
                    doc = docx.Document(io.BytesIO(file_bytes))
                    for para in doc.paragraphs:
                        resume_text += para.text + '\n'
                except Exception as e:
                    result = {"error": f"DOCX parse error: {e}"}

        if resume_text.strip() and role and result is None:
            # 1) Call AI separately so DB errors don't overwrite AI success
            result = analyze_resume(resume_text, role)

            # 2) Save to DB in its own try/except
            if not result.get("error"):
                db = SessionLocal()
                try:
                    user = db.query(tables.User).filter_by(email=session['user']).first()
                    if user:
                        report = tables.Report(
                            user_id=user.id,
                            resume_text=resume_text,
                            result=json.dumps(result)
                        )
                        db.add(report)
                        db.commit()
                except Exception as db_err:
                    print("DB SAVE ERROR:", repr(db_err))
                    # Do NOT overwrite result; just log DB error
                finally:
                    db.close()

    return render_template('dashboard.html', user=session['user'], result=result)


# ----- HISTORY -----:       
@app.route('/history')
def history():
    if 'user' not in session:
        return redirect('/login')

    db = SessionLocal()
    user = db.query(tables.User).filter_by(email=session['user']).first()
    reports = db.query(tables.Report).filter_by(user_id=user.id).all()

    parsed_reports = []
    for r in reports:
        try:
            parsed_result = json.loads(r.result)
        except Exception:
            parsed_result = {}
        parsed_reports.append({
            'resume': r.resume_text,
            'result': parsed_result
        })

    return render_template('history.html', reports=parsed_reports)


# ----- LOGOUT -----:
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/login')




























if __name__ == '__main__':
    app.run(debug=True)