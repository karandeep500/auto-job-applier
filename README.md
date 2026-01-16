# 🚀 Auto Job Applier (Python) — Beginner Friendly Guide

This project is designed so that **even a complete beginner** can use it
to automate job applications safely.

You do NOT need:
- Java knowledge
- Spring Boot
- Web scraping skills

You ONLY need:
- Basic Python
- A Gmail account
- Patience to follow steps

---

## ❓ What Does This Project Do (In Simple Words)

Imagine this daily task:
1. You read LinkedIn job posts
2. You copy HR emails
3. You send the same resume again and again
4. You forget who you already contacted

👉 This project does all of that **automatically**, except LinkedIn browsing.

It:
- Reads job posts from a text file
- Decides if the job matches your profile
- Sends a polite email with your resume attached
- Saves history so you never reapply accidentally

---

## ⚠️ Very Important Rules (Please Read)

✔ This project does NOT hack or scrape LinkedIn  
✔ You must manually copy job posts  
✔ Always start with DRY RUN mode  
✔ Never spam recruiters  

---

## 🖥 System Requirements

| Item | Needed |
|----|------|
| OS | Windows / Linux / macOS |
| Python | 3.10 or higher |
| Gmail | Yes |
| Internet | Yes |

Check Python:
```bash
python --version
```

---

## 📁 Folder Structure Explained Like You’re New

```
auto-job-applier/
│
├── app/                # Python code (DO NOT PANIC)
│
├── data/
│   ├── hr_emails.txt   # YOU paste job posts here
│   └── email_tracking.xlsx  # Auto-created (DO NOT EDIT)
│
├── resumes/            # Your resume PDFs (PRIVATE)
│
├── .env.python         # Python job config
├── .env.java           # Java job config
├── .env.android        # Android job config
├── .env.devops         # DevOps job config
│
├── run.py              # YOU run this file
└── README.md
```

👉 If confused, remember:
**You mainly touch only 3 things**
- `hr_emails.txt`
- `.env.*`
- `run.py`

---

## 🔁 What is a Profile? (Very Important)

A **profile** means:
- One job type
- One resume
- One email behavior

Example:
- Python → Python resume → Python jobs
- Java → Java resume → Java jobs
- Android → Android resume → Java Gmail
- DevOps → DevOps resume → DevOps jobs

Profiles help keep applications clean.

---

## 🔐 Gmail Setup (Most Common Confusion)

### ❓ Why Gmail App Password?
Google blocks apps from using your normal password.

So we:
1. Enable **2-Step Verification**
2. Generate **App Password**
3. Use it in `.env`

### Steps:
1. Go to https://myaccount.google.com/security
2. Turn ON **2-Step Verification**
3. Open **App passwords**
4. Create password for **Mail**
5. Copy the 16-character password

⚠️ Use this password, NOT your Gmail password.

---

## 📝 Creating `.env` File (Example)

Create `.env.python`:

```env
PROFILE=python

GMAIL_USERNAME=your_email@gmail.com
GMAIL_APP_PASSWORD=your_app_password

APPLICANT_NAME=Your Name
APPLICANT_PHONE=+91XXXXXXXXXX
APPLICANT_EXPERIENCE=Python Developer – 2+ years
APPLICANT_SKILLS=Python, FastAPI, SQL

APPLICANT_RESUME_PATH=resumes/python_resume.pdf

EMAIL_DRY_RUN=true
```

👉 Change values, not variable names.

---

## 📄 Job Input File (`hr_emails.txt`)

Paste job posts like this:

```
Feed post
Hiring Python Developer with 2 years experience
Skills: Python, FastAPI
Email: hr@company.com
```

Rules:
- Must start with `Feed post`
- Must contain email
- Experience must be 0–5 years

---

## 🧪 First Test (Safe Mode)

Activate environment:
```powershell
venv\Scripts\activate
```

Run:
```powershell
$env:PROFILE="python"
python run.py
```

Expected:
```
[DRY RUN] Email NOT sent
```

✔ This is GOOD

---

## ✉️ When Ready to Send Real Emails

Change in `.env`:
```env
EMAIL_DRY_RUN=false
```

⚠️ Start with max 2–3 emails only.

---

## 📊 Output Files Explained

| File | Meaning |
|----|--------|
| email_tracking.xlsx | History of sent emails |
| Terminal logs | What happened |

---

## 🔐 Safety & GitHub Rules

NEVER upload:
- `.env.*`
- `resumes/`
- `email_tracking.xlsx`

Already handled by `.gitignore`.

---

## 🏁 Final Advice

Start slow.
Test daily.
Respect recruiters.

Automation works best when used responsibly.

---

## 📜 License

This project is licensed under **Creative Commons Attribution-NonCommercial 4.0**.

- Personal and educational use is allowed
- Commercial use is strictly prohibited


## 👤 Author

Karan Deep  
Built with ❤️ in Python
