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
- Matches Python/backend, cloud, AI/ML, and QA automation jobs, including Playwright
- Uses the detected job title in the email subject and body
- Reads your attached resume and highlights skills relevant to each role and JD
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
├── .env / .env.python  # Python job config
├── .env.qa             # Optional QA-only job config
├── .env.cloud          # Optional cloud-only job config
├── .env.ai             # Optional AI-only job config
│
├── run.py              # YOU run this file
└── README.md
```

👉 If confused, remember:
**You mainly touch only 3 things**
- `hr_emails.txt`
- `.env` / `.env.*`
- `run.py`

---

## 🔁 What is a Profile? (Very Important)

A **profile** means:
- A set of allowed job types
- One resume
- One email behavior

Example:
- `python` (default) → Python/backend, cloud/DevOps, AI/ML, and QA automation jobs
- `qa` → QA, quality assurance, SDET, and test automation jobs
- `cloud` → AWS, Azure, GCP, and cloud jobs
- `ai` → AI, generative AI, machine learning, and LLM jobs

Your current `PROFILE=python` includes all four job families. Paste mixed JDs
into `data/hr_emails.txt`, with `Feed post` before each separate JD, then run
`python run.py` from the project directory with your virtual environment active.
The app selects a role for each eligible post and uses it in that post's email.
You do not need to split the file by role or switch profiles between runs.

The app loads `.env` when it exists. Otherwise it loads `.env.<PROFILE>`.
Each configuration supplies one resume and your applicant details.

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
APPLICANT_RESUME_PATH=resumes/python_resume.pdf

EMAIL_DRY_RUN=true
```

👉 Change values, not variable names.

Install dependencies in your active virtual environment with
`python -m pip install -r requirements.txt`. Resume reading uses `pypdf` and
runs locally; no AI API key is needed.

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
- Must contain an application email
- Must look like a real recruiter/job-opening post
- Vendor hotlists, candidate/job-seeker posts, and learner posts are ignored
- The requested experience range must overlap 0–4 years, or not be explicitly listed

### Supported roles and role-specific subjects

QA titles include QA Developer, QA Automation Engineer, Quality Assurance
Developer/Engineer, SDET, Test Automation Engineer, and Playwright Developer.
Recognized testing skills include Playwright, Selenium, Cypress, Pytest,
Robot Framework, Postman, REST Assured, TestNG, JUnit, Cucumber, Behave,
JMeter, Gatling, k6, and API/UI/regression testing.

AI titles include AI Engineer/Developer, Generative AI Engineer/Developer,
GenAI Developer, AI/ML Engineer, Machine Learning Engineer, and LLM Engineer.
Recognized tools include LangChain, LangGraph, LlamaIndex, RAG, PyTorch,
TensorFlow, scikit-learn, and Hugging Face.

For example, a mixed input file:

```text
Feed post
Hiring QA Automation Engineer
Experience: 2–4 years
Skills: Playwright, Python, Pytest, API testing, CI/CD
Send your resume to qa-hiring@example.com

Feed post
Hiring Cloud Developer
Experience: 2–4 years
Skills: AWS, Terraform
Send your resume to cloud-hiring@example.com

Feed post
Hiring AI Engineer
Experience: 2–4 years
Skills: Python, LangChain, RAG
Send your resume to ai-hiring@example.com

Feed post
Hiring Python Developer
Experience: 2–4 years
Skills: Python, FastAPI
Send your resume to python-hiring@example.com
```

The email subject follows the detected advertised role:

| Job title in the post | Email subject |
|---|---|
| QA Developer | Application for QA Developer Position |
| QA Automation Engineer | Application for QA Automation Engineer Position |
| Quality Assurance Developer | Application for Quality Assurance Developer Position |
| SDET | Application for SDET Position |
| Cloud Developer | Application for Cloud Developer Position |
| AWS Cloud Developer | Application for AWS Cloud Developer Position |
| AI Engineer | Application for AI Engineer Position |
| GenAI Developer | Application for GenAI Developer Position |
| AI/ML Engineer | Application for AI/ML Engineer Position |
| Python Developer | Application for Python Developer Position |

Titles marked with `Role:`, `Position:`, `Job Title:`, or hiring language are
preferred over incidental role mentions. More specific titles, such as
AWS Cloud Developer, are kept. If a post advertises multiple eligible roles,
the first role at the highest matching priority is selected.

The selected role also appears in the email body and successful-send history.
The app reads the PDF at `APPLICANT_RESUME_PATH` and selects up to eight relevant
skills from that resume for each email. Core role skills come first; skills
also mentioned in the JD are prioritized within each group. For example:

| Role | Skills highlighted when present in your resume |
|---|---|
| QA | Playwright, Pytest, test automation, API/unit/integration testing, Postman |
| Cloud | AWS, Docker, Kubernetes, CI/CD, GitHub Actions, Linux, Grafana |
| AI | Generative AI, LLMs, RAG, Agentic AI, LangChain, LangGraph |
| Python | Python, FastAPI, Flask, REST APIs, PostgreSQL, SQL, microservices |

Python may appear as a supporting skill in QA emails, after the testing skills.
A tool appearing only in the JD is never added to your claimed skills. The old
`APPLICANT_SKILLS` and `APPLICANT_EXPERIENCE` values are no longer inserted into
emails, so QA applications do not repeat a fixed Python backend introduction.
Your name, phone number, and resume path still come from the configuration.

The same resume is attached to all emails. Replacing that PDF updates the
skills used on the next run. It must contain selectable text; if the PDF is
unreadable or no core skills for a role are found, that email is skipped with
a log message.

Each separate JD needs its own `Feed post` marker and application email.
Successful recipients are recorded and skipped on later runs, including when
the same email appears in a different JD. `EMAIL_DRY_RUN=false` sends emails;
`EMAIL_DRY_RUN=true` previews them. Experience, blocked-recipient, skill, and
session-limit checks still apply to mixed input.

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

The dry-run log shows the subject, full personalized body, and resume path. To preview
without changing your saved email setting:

```bash
# macOS / Linux
EMAIL_DRY_RUN=true python run.py
```

```powershell
$env:EMAIL_DRY_RUN="true"
python run.py
```

Run the automated checks with the project's virtual environment activated:

```bash
python -m unittest discover -s tests -v
```

These checks use synthetic job posts and mocked SMTP/tracking services.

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
- `data/hr_emails.txt` (dynamic LinkedIn/job-post input)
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
