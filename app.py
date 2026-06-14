import streamlit as st
import plotly.express as px
from resume_parser import extract_resume_text
from skill_extractor import extract_skills
from matcher import calculate_ats_score
from similarity import calculate_similarity
from bert_similarity import calculate_bert_similarity
from recommendations import generate_recommendations
from report_generator import generate_report


st.title("Resume ATS Analyzer")

uploaded_resume = st.file_uploader(
    "Upload Resume PDF",
    type=["pdf"]
)

job_description = st.text_area(
    "Paste Job Description Here",
    height=250
)

if uploaded_resume and job_description:

    if st.button("Analyze Resume"):

        with open("temp_resume.pdf", "wb") as f:
            f.write(uploaded_resume.read())

        resume_text = extract_resume_text(
            "temp_resume.pdf"
        )

        jd_text = job_description
        
        resume_skills = extract_skills(
            resume_text
        )

        jd_skills = extract_skills(
            jd_text
        )

        score, matched, missing = calculate_ats_score(
            resume_skills,
            jd_skills
            )

        similarity_score = calculate_similarity(
            resume_text,
            jd_text
        )
        bert_score = calculate_bert_similarity(
            resume_text,
            jd_text
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "ATS Score",
                f"{score:.2f}%"
            )
            st.progress(score/100)

        with col2:
            st.metric(
                "TF-IDF Similarity",
                f"{similarity_score:.2f}%"
            )
            st.progress(similarity_score/100)

        with col3:
            st.metric(
                "BERT Similarity",
                f"{bert_score:.2f}%"
            )
            st.progress(
                float(bert_score) / 100
            )

        st.subheader("Skill Match Analysis")

        fig = px.pie(
            values=[
                len(matched),
                len(missing)
            ],
            names=[
                "Matched Skills",
                "Missing Skills"
            ],
            title="Resume Skill Match"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.subheader("Matched Skills")

        for skill in matched:
            st.write("✅", skill)

        st.subheader("Missing Skills")

        for skill in missing:
            st.write("❌", skill)
    
        recommendations = generate_recommendations(
            missing
        )
        report = generate_report(
            score,
            similarity_score,
            matched,
            missing,
            recommendations
        )

        st.subheader(
            "Resume Improvement Suggestions"
        )

        for rec in recommendations:
            st.write("💡", rec)
        st.subheader("Final Recommendation")
        if score >= 80:
            st.success("Strong Match ✅")
        elif score >= 60:
            st.warning("Moderate Match ⚠️")
        else:
            st.error("Low Match ❌")
    
        st.subheader("Summary")
        st.write(
            f"Your resume matches {len(matched)} required skills and is missing {len(missing)} skills."
        )
        st.subheader("Download Report")

        st.download_button(
            label="Download ATS Report",
            data=report,
            file_name="ATS_Report.txt",
            mime="text/plain"
        )