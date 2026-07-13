# 🚀 AI Resume Analyzer 📝

The **AI Resume Analyzer** is an AI-powered web application that helps recruiters and job seekers evaluate resumes against a job description using **Natural Language Processing (NLP)**, **Sentence Transformers**, and **Large Language Models (LLMs)**.

The application simulates an **Applicant Tracking System (ATS)** by calculating resume-job similarity, generating detailed AI feedback, and ranking multiple candidates based on their overall performance.

---

# ✨ Features

## 📂 Multiple Resume Upload

* Upload one or multiple PDF resumes simultaneously.
* Analyze all resumes against the same job description.

## 📄 Resume Text Extraction

* Extracts text from PDF resumes using **pdfminer.six**.

## 📊 ATS Similarity Score

* Uses **Sentence Transformers** to calculate semantic similarity between the resume and the job description.

## 🤖 AI Resume Evaluation

* Uses **Groq Llama 3.3 70B** to analyze:

  * Skills
  * Experience
  * Education
  * Projects
  * ATS Compatibility

## 🏆 Candidate Ranking

* Automatically ranks uploaded resumes from best to worst based on the combined ATS and AI scores.

## 📈 AI & ATS Scores

Displays:

* ATS Score
* AI Evaluation Score
* Final Combined Score

## 📑 Detailed AI Report

Provides:

* ✅ Strengths
* ⚠️ Missing Skills
* ❌ Weaknesses
* 📌 Improvement Suggestions

## 📥 Download Reports

Download an individual AI evaluation report for every uploaded resume.

## 🎨 Modern UI

* Responsive Streamlit interface
* Dark theme
* Progress indicator
* Expandable reports

---

# 🛠️ Technologies Used

* Python
* Streamlit
* pdfminer.six
* Sentence Transformers
* Scikit-learn
* Groq API
* dotenv
* Regular Expressions (Regex)

---

# ⚙️ Setup & Run

## 1. Clone the Repository

```bash
git clone https://github.com/Sahanabl26/AI-Resume-Analyzer.git
cd AI-Resume-Analyzer
```

---

## 2. Create Virtual Environment

```bash
python -m venv myenv
```

Activate the virtual environment.

### Windows

```bash
myenv\Scripts\activate
```

### macOS/Linux

```bash
source myenv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create a **.env** file in the project directory.

```text
GROQ_API_KEY=your_api_key_here
```

Get your API key from:

https://groq.com/

---

## 5. Run the Application

```bash
streamlit run main.py
```

---

## 6. Open in Browser

```
http://localhost:8501
```

---

# 📌 Workflow

```
Upload One or More Resumes
            │
            ▼
Extract Resume Text
            │
            ▼
Compare with Job Description
            │
            ▼
Calculate ATS Score
            │
            ▼
Generate AI Evaluation
            │
            ▼
Calculate Final Score
            │
            ▼
Rank Candidates
            │
            ▼
Download Individual Reports
```

---

# 📷 Application Features

* Upload multiple PDF resumes
* Compare resumes with a single job description
* ATS similarity scoring
* AI-powered resume evaluation
* Resume ranking leaderboard
* Expandable detailed reports
* Report download option

---

# 🔮 Future Enhancements

* Export results to Excel/CSV
* Skill gap visualization
* Resume keyword highlighting
* Interview question generation
* Candidate dashboard
* Recruiter analytics
* Job recommendation system

---

# 👩‍💻 Developer

**Developed by Sahana**

---

# ⭐ Support

If you found this project useful, please consider giving it a **⭐ Star** on GitHub.

Your support helps improve the project and motivates future development.

---

# 🎉 You're Ready!

Upload one or multiple resumes, compare them against a job description, rank candidates, and generate AI-powered evaluation reports instantly. 🚀
