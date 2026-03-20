# 🚀 AI Resume Analyzer 📝

The **AI Resume Analyzer** is a smart web-based application that helps job seekers evaluate and improve their resumes by comparing them with a job description using AI and NLP models. It simulates how ATS systems and recruiters analyze resumes.

---

## 🔍 Features

- 📄 Extracts text from PDF resumes  
- 🧾 Compares resume with job description  
- 📊 Calculates ATS similarity score  
- 🤖 Generates AI-based evaluation with scores  
- 💡 Provides improvement suggestions  
- 📥 Downloadable report  

---

## ⚙️ Setup & Run

### 1. Clone the Repository

git clone https://github.com/Sahanabl26/AI-Resume-Analyzer.git  
cd AI-Resume-Analyzer  

---

### 2. Create Virtual Environment

python -m venv myenv  

Activate (Windows):

myenv\Scripts\activate  

---

### 3. Install Dependencies

pip install -r requirements.txt  

---

### 4. Setup Environment Variables

Create a `.env` file in the root directory and add:

GROQ_API_KEY=your_api_key_here  

Get your API key from: https://groq.com/

---

### 5. Run the Application

streamlit run main.py  

---

### 6. Open in Browser

http://localhost:8501  

---

## 🔧 Customization

- Modify prompt in main.py  
- Change embedding model  
- Switch LLM provider  
- Customize UI  

---

## ⭐ Support

If you found this project helpful, give it a ⭐ on GitHub!

---

# 🎉 You're Ready!

Upload your resume and analyze it 🚀
