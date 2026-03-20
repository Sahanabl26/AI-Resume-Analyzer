import streamlit as st
from pdfminer.high_level import extract_text
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from groq import Groq
import re
from dotenv import load_dotenv
import os

# -------- UI CONFIG --------
st.set_page_config(page_title="Resume Evaluator", layout="centered")

# -------- STYLING --------
st.markdown("""
<style>

/* BACKGROUND */
.stApp {
    background: linear-gradient(135deg, #0f172a, #1e293b);
}

/* MAIN CONTAINER CENTERING */
section.main {
    display: flex;
    justify-content: center;
}

/* INNER CONTENT (CARD POSITION FIX) */
.block-container {
    max-width: 700px;
    width: 100%;
    margin-top: 100px;
    background-color: #111827;
    padding: 2rem;
    border-radius: 15px;
    box-shadow: 0px 0px 25px rgba(0,0,0,0.6);
}

/* TITLE */
h1 {
    text-align: center;
    color: #22c55e;
    font-size: 40px;
}

/* SUBTITLE */
.subtitle {
    text-align: center;
    color: #94a3b8;
    margin-bottom: 20px;
}

/* BUTTON */
.stButton > button {
    background: linear-gradient(90deg, #22c55e, #16a34a);
    color: white;
    border-radius: 10px;
    height: 3em;
    width: 100%;
    font-size: 16px;
}

/* INPUT */
textarea, input {
    border-radius: 8px !important;
}

/* FILE UPLOAD */
section[data-testid="stFileUploader"] {
    background-color: #1e293b;
    padding: 10px;
    border-radius: 10px;
}

/* SCORE BOX */
[data-testid="column"] {
    background-color: #020617;
    padding: 15px;
    border-radius: 12px;
    text-align: center;
}

</style>
""", unsafe_allow_html=True)

# -------- LOAD ENV --------
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

# -------- SESSION STATE --------
if "form_submitted" not in st.session_state:
    st.session_state.form_submitted = False
if "resume" not in st.session_state:
    st.session_state.resume = ""
if "job_desc" not in st.session_state:
    st.session_state.job_desc = ""

# -------- TITLE --------
st.markdown("<h1>Smart Resume Evaluator 🚀</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>AI-powered resume analysis & scoring</p>", unsafe_allow_html=True)

# -------- FUNCTIONS --------
def extract_pdf_text(uploaded_file):
    try:
        return extract_text(uploaded_file)
    except:
        st.error("Error reading PDF")
        return ""

def calculate_similarity_bert(text1, text2):
    model = SentenceTransformer('sentence-transformers/all-mpnet-base-v2')
    emb1 = model.encode([text1])
    emb2 = model.encode([text2])
    return cosine_similarity(emb1, emb2)[0][0]

def get_report(resume, job_desc):
    client = Groq(api_key=api_key)

    prompt = f"""
    Analyze resume vs job description.
    Give scores out of 5 with explanation using ✅ ❌ ⚠️.
    IMPORTANT: Always include scores like 4/5
    End with suggestions.

    Resume: {resume}
    Job: {job_desc}
    """

    chat = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model="llama-3.3-70b-versatile",
    )
    return chat.choices[0].message.content

# 🔥 FIXED SCORE EXTRACTION
def extract_scores(text):
    pattern = r'(?:score[:\-\s]*)?(\d+(?:\.\d+)?)\s*/\s*5'
    matches = re.findall(pattern, text, re.IGNORECASE)
    return [float(x) for x in matches]

# -------- FORM --------
if not st.session_state.form_submitted:
    with st.form("form"):
        resume_file = st.file_uploader("📂 Upload Resume (PDF)", type="pdf")
        st.session_state.job_desc = st.text_area("📝 Job Description")

        submitted = st.form_submit_button("🔍 Analyze Resume")

        if submitted:
            if resume_file and st.session_state.job_desc:
                st.info("Processing...")
                st.session_state.resume = extract_pdf_text(resume_file)
                st.session_state.form_submitted = True
                st.rerun()
            else:
                st.warning("Upload both inputs")

# -------- RESULTS --------
if st.session_state.form_submitted:
    st.info("Generating results...")

    ats_score = calculate_similarity_bert(
        st.session_state.resume,
        st.session_state.job_desc
    )

    report = get_report(
        st.session_state.resume,
        st.session_state.job_desc
    )

    scores = extract_scores(report)

    # 🔥 FIXED SAFE CALCULATION
    if len(scores) > 0:
        avg_score = sum(scores) / (5 * len(scores))
    else:
        avg_score = 0

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 📊 ATS Score")
        st.markdown(f"<h2 style='color:#22c55e'>{round(ats_score*100,2)}%</h2>", unsafe_allow_html=True)

    with col2:
        st.markdown("### 🧠 AI Score")
        st.markdown(f"<h2 style='color:#22c55e'>{round(avg_score*100,2)}%</h2>", unsafe_allow_html=True)

    st.success("Analysis complete!")

    st.subheader("📑 Report")

    st.markdown(f"""
    <div style='background:#020617;padding:15px;border-radius:12px'>
    {report}
    </div>
    """, unsafe_allow_html=True)

    st.download_button("⬇ Download Report", report)

    st.markdown("---")
    st.markdown("<p style='text-align:center;color:#94a3b8;'>✨ Developed by Sahana</p>", unsafe_allow_html=True)