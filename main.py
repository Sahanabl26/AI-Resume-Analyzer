import streamlit as st
from pdfminer.high_level import extract_text
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from groq import Groq
import re
from dotenv import load_dotenv
import os

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Smart Resume Evaluator",
    page_icon="📄",
    layout="centered"
)

# ---------------- CSS ----------------
st.markdown("""
<style>

/* Background */
.stApp{
    background:linear-gradient(135deg,#0f172a,#1e293b);
}

/* Main Card */
.block-container{
    max-width:850px;
    margin-top:40px;
    background:#111827;
    padding:2rem;
    border-radius:18px;
    box-shadow:0 0 25px rgba(0,0,0,0.5);
}

/* Title */
h1{
    text-align:center;
    color:#22c55e;
}

/* Subtitle */
.subtitle{
    text-align:center;
    color:#94a3b8;
    margin-bottom:20px;
}

/* Button */
.stButton>button{
    width:100%;
    background:linear-gradient(90deg,#22c55e,#16a34a);
    color:white;
    border-radius:10px;
    height:3em;
    font-size:16px;
}
            /* File Uploader */
section[data-testid="stFileUploader"]{
    background:#1e293b;
    padding:15px;
    border-radius:12px;
}

/* Metric Cards */
[data-testid="column"]{
    background:#020617;
    padding:15px;
    border-radius:12px;
}

/* Expander */
.streamlit-expanderHeader{
    font-size:18px;
    font-weight:bold;
}

</style>
""", unsafe_allow_html=True)

# ---------------- LOAD ENV ----------------
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

# ---------------- LOAD MODEL ONLY ONCE ----------------
@st.cache_resource
def load_model():
    return SentenceTransformer(
        "sentence-transformers/all-mpnet-base-v2"
    )

model = load_model()

# ---------------- SESSION STATE ----------------
if "results" not in st.session_state:
    st.session_state.results = []

if "job_desc" not in st.session_state:
    st.session_state.job_desc = ""

# ---------------- TITLE ----------------
st.markdown(
    "<h1>Smart Resume Evaluator 🚀</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p class='subtitle'>Upload multiple resumes and compare them instantly.</p>",
    unsafe_allow_html=True
)
# ---------------- FUNCTIONS ----------------

def extract_pdf_text(uploaded_file):
    """Extract text from uploaded PDF."""
    try:
        return extract_text(uploaded_file)
    except Exception:
        st.error(f"Unable to read {uploaded_file.name}")
        return ""


def calculate_similarity_bert(resume_text, job_text):
    """Calculate ATS similarity using Sentence Transformer."""
    emb1 = model.encode([resume_text])
    emb2 = model.encode([job_text])

    similarity = cosine_similarity(emb1, emb2)[0][0]
    return similarity


def get_report(resume, job_desc):
    """Generate AI evaluation using Groq."""

    client = Groq(api_key=api_key)

    prompt = f"""
You are an ATS Resume Evaluator.

Compare the resume with the job description.

Evaluate these sections:

1. Skills
2. Experience
3. Education
4. Projects
5. ATS Compatibility

Give each section a score out of 5.

Example:
Skills : 4/5
Experience : 3/5

Provide:
✅ Strengths
⚠️ Missing Skills
❌ Weaknesses
📌 Suggestions for improvement

Resume:
{resume}

Job Description:
{job_desc}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content


def extract_scores(report):
    """Extract all scores like 4/5 from AI report."""

    pattern = r'(\d+(?:\.\d+)?)\s*/\s*5'

    matches = re.findall(pattern, report)

    return [float(score) for score in matches]
# ---------------- INPUT FORM ----------------

with st.form("resume_form"):

    resume_files = st.file_uploader(
        "📂 Upload Resume(s)",
        type=["pdf"],
        accept_multiple_files=True
    )

    job_desc = st.text_area(
        "📝 Paste Job Description",
        height=220,
        placeholder="Paste the complete job description here..."
    )

    analyze = st.form_submit_button("🚀 Analyze Resumes")


# ---------------- ANALYSIS ----------------

if analyze:

    if not resume_files:
        st.warning("Please upload at least one resume.")

    elif not job_desc.strip():
        st.warning("Please enter the job description.")

    else:

        st.session_state.results = []

        progress = st.progress(0)

        total = len(resume_files)

        for index, resume in enumerate(resume_files):

            resume_text = extract_pdf_text(resume)

            ats_score = calculate_similarity_bert(
                resume_text,
                job_desc
            )

            report = get_report(
                resume_text,
                job_desc
            )

            scores = extract_scores(report)

            if len(scores) > 0:
                ai_score = (sum(scores) / (5 * len(scores))) * 100
            else:
                ai_score = 0

            final_score = ((ats_score * 100) + ai_score) / 2

            st.session_state.results.append({
                "name": resume.name,
                "ats": round(ats_score * 100, 2),
                "ai": round(ai_score, 2),
                "final": round(final_score, 2),
                "report": report
            })

            progress.progress((index + 1) / total)

        progress.empty()
        st.success("✅ Analysis Completed Successfully!")
        # ---------------- DISPLAY RESULTS ----------------

if len(st.session_state.results) > 0:

    # Sort by Final Score
    st.session_state.results.sort(
        key=lambda x: x["final"],
        reverse=True
    )

    st.markdown("---")
    st.header("🏆 Resume Ranking")

    rank_data = []

    for i, result in enumerate(st.session_state.results, start=1):
        rank_data.append({
            "Rank": i,
            "Resume": result["name"],
            "ATS Score (%)": result["ats"],
            "AI Score (%)": result["ai"],
            "Final Score (%)": result["final"]
        })

    st.table(rank_data)

    st.markdown("---")
    st.header("📑 Detailed Analysis")

    for i, result in enumerate(st.session_state.results, start=1):

        with st.expander(f"#{i} - {result['name']}"):

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "ATS Score",
                    f"{result['ats']}%"
                )

            with col2:
                st.metric(
                    "AI Score",
                    f"{result['ai']}%"
                )

            with col3:
                st.metric(
                    "Final Score",
                    f"{result['final']}%"
                )

            st.markdown("### 🤖 AI Evaluation")

            st.markdown(result["report"])

            st.download_button(
                label=f"⬇ Download Report ({result['name']})",
                data=result["report"],
                file_name=result["name"].replace(".pdf", "") + "_report.txt",
                mime="text/plain",
                key=f"download_{i}"
            )

    st.markdown("---")
    st.markdown(
        "<center><h4 style='color:#94a3b8;'>✨ Developed by Sahana</h4></center>",
        unsafe_allow_html=True
    )
