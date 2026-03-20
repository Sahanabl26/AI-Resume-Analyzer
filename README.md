🚀 AI Resume Analyzer 📝

The AI Resume Analyzer is a smart web-based application that helps job seekers evaluate and improve their resumes by comparing them with a specific job description.
It uses AI + NLP models to simulate how Applicant Tracking Systems (ATS) and recruiters assess resumes.

🔍 Features
📄 1. Resume Text Extraction

Upload your resume (PDF), and the app automatically extracts and processes the content for analysis.

🧾 2. Job Description Input

Provide a job description to define the criteria for evaluation.

📊 3. ATS Similarity Score

Using Sentence Transformers (BERT-based model), the app calculates how closely your resume matches the job description in terms of:

Keywords

Context

Relevance

🤖 4. AI-Powered Evaluation

Powered by Groq LLM (LLaMA 3.3), the system generates a detailed report:

Scores each section (out of 5)

Uses indicators like ✅ ❌ ⚠️

Provides human-like explanations

💡 5. Actionable Feedback

Get personalized suggestions to improve:

Skills alignment

Resume structure

Keyword optimization

📥 6. Downloadable Report

Download the analysis report for future reference and improvements.

🎯 Why Use This Tool?

✔ Improve ATS compatibility
✔ Get AI-based resume feedback instantly
✔ Increase chances of shortlisting
✔ Save time and effort

This project is ideal for:

Job seekers

Students

Developers exploring AI in HR-tech

⚙️ Installation Guide
✅ Prerequisites

Python installed

Git installed

1️⃣ Clone the Repository
git clone https://github.com/Sahanabl26/AI-Resume-Analyzer.git
cd AI-Resume-Analyzer
2️⃣ Create Virtual Environment
python -m venv myenv

Activate it:

myenv\\Scripts\\activate   # Windows
3️⃣ Install Dependencies
pip install -r requirements.txt
4️⃣ Setup Environment Variables

Create a .env file in the root directory:

GROQ_API_KEY=your_api_key_here

👉 Get your API key from: https://groq.com/

5️⃣ Run the Application
streamlit run main.py
6️⃣ Open in Browser
http://localhost:8501
🔧 Customization Options

You can easily modify:

🔹 Prompt in main.py for different AI outputs

🔹 Embedding model (sentence-transformers)

🔹 LLM provider (Groq → OpenAI / others)

🔹 UI styling and layout
