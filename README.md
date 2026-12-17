# 🛡️ JobGuard AI — Fake Job Detection & Career Safety Platform

> **AI-powered Streamlit web application** for detecting fake job postings, analyzing resumes, scoring application safety, and protecting job seekers from scams.

---

## 🚀 Features

| Module | Description |
|---|---|
| 🤖 ML Detection | Logistic Regression + Random Forest on TF-IDF features |
| 💳 Payment Scanner | Detects registration fees, training fees, deposits |
| 🔤 Keyword Scanner | 30+ scam keyword detection with highlighting |
| 🛡️ Safety Score | Composite 0–100 score with grade (A–F) |
| 📄 Resume Analyzer | PDF upload, skill extraction, job match scoring |
| 💼 Job Portal | Browse, search, filter, save, and apply for jobs |
| 📊 Dashboard | Interactive Plotly charts — pie, bar, line charts |
| 👤 Profile | Applications, saved jobs, analysis history |
| 🔐 Auth | bcrypt password hashing, session management |
| 🛡️ Admin Panel | User/job management, analytics, CSV export |

---

## 📁 Project Structure

```
Fake job/
├── app.py                      # Main Streamlit entry point
├── config.py                   # Global settings & constants
├── requirements.txt
├── README.md
│
├── database/
│   ├── __init__.py
│   └── db_manager.py           # All SQLite CRUD operations
│
├── auth/
│   ├── __init__.py
│   └── auth_manager.py         # bcrypt auth & session management
│
├── ml/
│   ├── __init__.py
│   ├── text_cleaner.py         # Text preprocessing pipeline
│   ├── train_model.py          # Training script (LR + RF)
│   └── predictor.py            # Load models & predict
│
├── pages/
│   ├── home.py                 # Landing page
│   ├── login.py                # Login / Signup
│   ├── dashboard.py            # User dashboard
│   ├── job_portal.py           # Job browsing & application
│   ├── job_analyzer.py         # Fake job detection UI
│   ├── resume_analyzer.py      # Resume upload & matching
│   ├── profile.py              # User profile
│   └── admin_panel.py          # Admin control panel
│
├── utils/
│   ├── __init__.py
│   ├── scam_detector.py        # Keyword & payment detection
│   ├── safety_score.py         # Composite safety scoring
│   ├── resume_parser.py        # PDF extraction & skill matching
│   └── css_loader.py           # CSS injection utilities
│
├── assets/
│   └── style.css               # Global dark-mode CSS
│
├── datasets/
│   └── generate_dataset.py     # Synthetic dataset generator
│
└── models/                     # Auto-created on first run
    ├── model_lr.pkl
    ├── model_rf.pkl
    └── vectorizer.pkl
```

---

## ⚙️ Installation

### 1. Clone / Download
```bash
cd "Fake job"
```

### 2. Create Virtual Environment (Recommended)
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Train ML Models (Optional — auto-trains on first run)
```bash
python ml/train_model.py
```

### 5. Run the Application
```bash
streamlit run app.py
```

Open your browser at **http://localhost:8501**

---

## 🔑 Default Credentials

| Role | Email | Password |
|---|---|---|
| Admin | `admin@jobguard.ai` | `Admin@123` |
| User | Create via Signup | Your choice |

---

## 🤖 Machine Learning Pipeline

```
Job Text (title + description + requirements + benefits)
        ↓
   Text Cleaning (lowercase, remove URLs, stopwords)
        ↓
   TF-IDF Vectorization (5000 features, bigrams)
        ↓
   ┌─────────────────┬──────────────────┐
   │ Logistic        │  Random Forest   │
   │ Regression      │  (100 trees)     │
   └────────┬────────┴────────┬─────────┘
            └────────┬────────┘
               Ensemble Average
                      ↓
          Prediction + Confidence + Risk Level
```

### Model Performance (Typical)
| Model | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| Logistic Regression | ~92% | ~91% | ~90% | ~90% |
| Random Forest | ~94% | ~93% | ~92% | ~92% |

---

## 🗄️ Database Schema

```sql
users           — id, full_name, email, password (bcrypt), created_at, is_active, resume_path
admin           — id, email, password (bcrypt), created_at
jobs            — id, title, company, location, salary, job_type, category, description, ...
applications    — id, user_id, job_id, applied_at, status, cover_letter, safety_score
saved_jobs      — id, user_id, job_id, saved_at
analysis_history— id, user_id, job_title, prediction, confidence, risk_level, safety_score, ...
```

---

## 🔐 Security Features

- ✅ **bcrypt** password hashing (work factor 12)
- ✅ Parameterized SQL queries (SQL injection prevention)
- ✅ Session-based authentication with role separation
- ✅ Email format validation on registration
- ✅ Strong password policy enforcement
- ✅ Admin route protection

---

## 🎨 UI Stack

- **Framework:** Streamlit 1.32+
- **Charts:** Plotly (pie, bar, line, gauge, radar)
- **Fonts:** Google Fonts — Outfit + Inter
- **Theme:** Dark mode with glassmorphism cards
- **CSS:** Custom CSS with animations, gradients, hover effects

---

## 📋 Pages Overview

| Page | Route | Auth Required |
|---|---|---|
| 🏠 Home | Default | No |
| 🔑 Login / Register | Nav | No |
| 📊 Dashboard | Nav | User |
| 💼 Job Portal | Nav | User |
| 🔬 Job Analyzer | Nav | User |
| 📄 Resume Analyzer | Nav | User |
| 👤 Profile | Nav | User |
| 🛡️ Admin Panel | Nav | Admin |

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Streamlit, Custom CSS, Plotly |
| Backend | Python 3.10+ |
| Database | SQLite3 |
| ML | Scikit-learn (TF-IDF, LR, RF) |
| Auth | bcrypt |
| PDF | PyPDF2 |

---

*Built for Final Year Project Demonstration — JobGuard AI v1.0*
