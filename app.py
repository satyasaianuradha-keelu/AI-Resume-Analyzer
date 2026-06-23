import streamlit as st
import matplotlib.pyplot as plt

from analyzer import extract_text
from analyzer import extract_skills

from ats import calculate_ats
from suggestions import generate_suggestions

st.set_page_config(
    page_title="Resume Analyzer",
    layout="wide"
)

st.title("📄 AI Resume Analyzer")

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx", "txt"]
)

required_skills_input = st.text_input(
    "Enter Required Skills (comma separated)"
)

if uploaded_file and required_skills_input:

    # Extract text
    resume_text = extract_text(uploaded_file)

    # Extract skills from resume
    resume_skills = extract_skills(resume_text)

    # User skills
    required_skills = [
        skill.strip()
        for skill in required_skills_input.split(",")
    ]

    # Matching logic (case-insensitive)
    matched_skills = []
    missing_skills = []

    resume_skills_lower = [
        skill.lower()
        for skill in resume_skills
    ]

    for skill in required_skills:

        if skill.lower() in resume_skills_lower:
            matched_skills.append(skill)

        else:
            missing_skills.append(skill)

    # Match %
    match_percentage = (
        len(matched_skills)
        /
        len(required_skills)
    ) * 100

    ats_score = calculate_ats(
        match_percentage
    )

    # Metrics
    st.subheader("📊 Analysis Results")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Match %",
        f"{match_percentage:.2f}%"
    )

    col2.metric(
        "ATS Score",
        ats_score
    )

    col3.metric(
        "Skills Found",
        len(resume_skills)
    )

    # Debug section
    st.subheader("🔍 Skills Detected From Resume")
    st.write(resume_skills)

    # Matched Skills
    st.subheader("✅ Matched Skills")
    st.success(matched_skills)

    # Missing Skills
    st.subheader("❌ Missing Skills")
    st.error(missing_skills)

    # Pie Chart
    fig, ax = plt.subplots()

    ax.pie(
        [
            len(matched_skills),
            len(missing_skills)
        ],
        labels=[
            "Matched",
            "Missing"
        ],
        autopct="%1.1f%%"
    )

    ax.set_title(
        "Skill Match Analysis"
    )

    st.pyplot(fig)

    # Suggestions
    st.subheader("💡 Suggestions")

    suggestions = generate_suggestions(
        missing_skills
    )

    for suggestion in suggestions:
        st.write("✅", suggestion)