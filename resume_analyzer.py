import PyPDF2
import spacy
import streamlit as st

nlp = spacy.load("en_core_web_sm")

st.title("Smart Resume Analyzer")

# Upload resume
resume_file = st.file_uploader("Upload your Resume (PDF)", type=["pdf"])
job_description = st.text_area("Paste Job Description")

if resume_file and job_description:
    reader = PyPDF2.PdfReader(resume_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()

    doc = nlp(text)
    jd_doc = nlp(job_description)

    resume_keywords = [token.text for token in doc if token.is_alpha and not token.is_stop]
    jd_keywords = [token.text for token in jd_doc if token.is_alpha and not token.is_stop]

    matches = set(resume_keywords).intersection(set(jd_keywords))
    score = (len(matches) / len(set(jd_keywords))) * 100

    st.subheader("Results:")
    st.write("Job Match Score:", round(score, 2), "%")
    st.write("Matched Skills:", matches)
