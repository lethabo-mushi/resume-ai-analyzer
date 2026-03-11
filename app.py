import streamlit as st
import spacy

nlp = spacy.load("en_core_web_sm")

skills = [
    "python",
    "sql",
    "machine learning",
    "data analysis",
    "statistics",
    "power bi",
    "excel",
    "pandas",
    "numpy",
    "data visualization"
]

st.title("AI Resume Skill Analyzer")

uploaded_file = st.file_uploader("Upload your resume", type=["txt"])

if uploaded_file is not None:
    text = uploaded_file.read().decode("utf-8")

    doc = nlp(text.lower())

    detected_skills = []

    for skill in skills:
        if skill in text.lower():
            detected_skills.append(skill)

    score = len(detected_skills) / len(skills) * 100

    missing_skills = list(set(skills) - set(detected_skills))

    st.subheader("Resume Match Score")
    st.write(f"{score:.2f}%")

    st.subheader("Detected Skills")
    st.write(detected_skills)

    st.subheader("Missing Skills")
    st.write(missing_skills)
