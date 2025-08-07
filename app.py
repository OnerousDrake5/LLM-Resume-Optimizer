import streamlit as st
from text_extractor import extract_text

from utils.llm import get_resume_feedback, generate_resume

st.set_page_config(page_title="LLM Resume Assistant", layout="wide")
st.title("🤖 LLM Resume Assistant")

tab1, tab2 = st.tabs(["📋 Resume Review", "📝 Resume Writer"])

with tab1:
    uploaded_file = st.file_uploader("Upload Your Resume (PDF)", type=["pdf"])
    job_desc = st.text_area("Paste Job Description", height=200)

    if uploaded_file:
        resume_text = extract_text(uploaded_file)
        st.subheader("Extracted Resume Text")
        st.text_area("Resume Text", resume_text, height=300)

        if st.button("Analyze Resume"):
            with st.spinner("Generating Feedback..."):
                feedback = get_resume_feedback(resume_text, job_desc)
            st.subheader("LLM Feedback")
            st.markdown(feedback)

with tab2:
    name = st.text_input("Your Name")
    role = st.text_input("Target Role")
    skills = st.text_area("List your skills (comma-separated)")
    experience = st.text_area("Describe past experiences")
    education = st.text_area("Educational background")

    if st.button("Generate Resume"):
        with st.spinner("Generating Resume..."):
            resume = generate_resume(name, role, skills, experience, education)
        st.subheader("Generated Resume")
        st.text_area("Resume Output", resume, height=400)
