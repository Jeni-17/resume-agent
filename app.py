import streamlit as st
from parser import extract_text
from agent import run_agent

st.set_page_config(page_title="AI Hiring Agent", layout="wide")

st.title("🤖 AI Hiring Agent (ATS-Based Screening)")

# JD Input
st.markdown("### 📄 Paste Job Description")
jd_text = st.text_area("Enter JD here", height=200)

# Resume Upload
st.markdown("### 📂 Upload Resumes")
resume_files = st.file_uploader(
    "Upload multiple resumes",
    type=["pdf", "docx"],
    accept_multiple_files=True
)

# Run Button
if st.button("🔍 Run AI Agent"):

    if not jd_text:
        st.warning("⚠️ Please paste the Job Description")
    elif not resume_files:
        st.warning("⚠️ Please upload at least one resume")
    else:
        resumes = {}

        with st.spinner("Analyzing candidates..."):
            for file in resume_files:
                path = f"temp_{file.name}"
                with open(path, "wb") as f:
                    f.write(file.read())

                resumes[file.name] = extract_text(path)

            results = run_agent(jd_text, resumes)  # already returns top 2

        st.success("✅ Analysis Complete!")

        st.markdown("## 🎯 Top 2 Candidates (ATS Ranking)")

        rank = 1
        for res in results:
            score_percent = round(res['score'] * 100, 2)

            st.markdown(f"### 🏆 Rank {rank}: {res['name']}")
            st.write(f"**ATS Score:** {score_percent}%")

            # Fit label
            if res['score'] > 0.8:
                st.success("🔥 Strong Fit")
            elif res['score'] > 0.6:
                st.info("✅ Good Fit")
            else:
                st.warning("⚠️ Low Fit")

            st.markdown("---")
            rank += 1