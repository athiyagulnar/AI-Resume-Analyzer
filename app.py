
import streamlit as st
import pandas as pd

from utils.resume_parser import extract_resume_text
from analyzer import analyze_resume


# Page configuration
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


# Custom design
st.markdown("""
<style>
    .main {
        background-color: #f7f9fc;
    }

    .main-title {
        font-size: 38px;
        font-weight: bold;
        color: #173b65;
        text-align: center;
    }

    .sub-title {
        color: #64748b;
        text-align: center;
        font-size: 16px;
    }

    .section-title {
        color: #173b65;
        font-size: 23px;
        font-weight: bold;
    }

    div[data-testid="stMetric"] {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
    }
</style>
""", unsafe_allow_html=True)


# Header
st.markdown(
    '<div class="main-title">📄 AI Resume Analyzer</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">Smart Resume Analysis & Job Skill Matching</div>',
    unsafe_allow_html=True
)

st.write("")

st.info(
    "Upload your resume and compare it with a job description. "
    "This tool provides estimated text similarity and skill matching, "
    "not hiring decisions."
)


# Input section
st.markdown(
    '<div class="section-title">1. Upload Your Resume</div>',
    unsafe_allow_html=True
)

uploaded_file = st.file_uploader(
    "Choose your resume PDF",
    type=["pdf"]
)

st.markdown(
    '<div class="section-title">2. Enter Job Description</div>',
    unsafe_allow_html=True
)

job_description = st.text_area(
    "Paste the job description",
    height=180,
    placeholder="Paste the job requirements and skills here..."
)


# Analyze button
if st.button("🔍 Analyze My Resume", type="primary"):

    if uploaded_file is None:
        st.error("Please upload your resume PDF.")

    elif not job_description.strip():
        st.error("Please enter a job description.")

    else:
        try:
            resume_text = extract_resume_text(uploaded_file)

            if not resume_text.strip():
                st.error(
                    "No readable text found. Please upload a "
                    "text-based PDF resume."
                )

            else:
                result = analyze_resume(
                    resume_text,
                    job_description
                )

                st.success("Resume analysis completed!")

                # Score cards
                st.markdown(
                    '<div class="section-title">3. Analysis Results</div>',
                    unsafe_allow_html=True
                )

                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        "Text Similarity",
                        f"{result['match_score']}%"
                    )

                with col2:
                    st.metric(
                        "Skill Match",
                        f"{result['skill_match']}%"
                    )

                st.progress(result["skill_match"] / 100)

                # Skills found
                st.markdown(
                    '<div class="section-title">4. Skills Found in Resume</div>',
                    unsafe_allow_html=True
                )

                if result["resume_skills"]:
                    st.write(
                        ", ".join(result["resume_skills"])
                    )
                else:
                    st.write("No listed skills found.")

                # Required skills
                st.markdown(
                    '<div class="section-title">5. Skills Required by Job</div>',
                    unsafe_allow_html=True
                )

                if result["job_skills"]:
                    st.write(
                        ", ".join(result["job_skills"])
                    )
                else:
                    st.write("No listed skills found.")

                # Missing skills
                st.markdown(
                    '<div class="section-title">6. Skills to Improve</div>',
                    unsafe_allow_html=True
                )

                if result["missing_skills"]:
                    for skill in result["missing_skills"]:
                        st.warning(f"Consider learning: {skill}")
                else:
                    st.success(
                        "All identified job skills appear in your resume!"
                    )

                # Download report
                report_data = {
                    "Category": [
                        "Text Similarity",
                        "Skill Match",
                        "Resume Skills",
                        "Required Skills",
                        "Missing Skills"
                    ],
                    "Result": [
                        f"{result['match_score']}%",
                        f"{result['skill_match']}%",
                        ", ".join(result["resume_skills"]),
                        ", ".join(result["job_skills"]),
                        ", ".join(result["missing_skills"])
                    ]
                }

                report_df = pd.DataFrame(report_data)

                csv_report = report_df.to_csv(
                    index=False
                ).encode("utf-8")

                st.markdown(
                    '<div class="section-title">7. Download Your Report</div>',
                    unsafe_allow_html=True
                )

                st.download_button(
                    label="📥 Download Analysis Report",
                    data=csv_report,
                    file_name="resume_analysis_report.csv",
                    mime="text/csv"
                )

                st.caption(
                    "Note: Results are estimates based on text similarity "
                    "and a predefined skill list."
                )

        except Exception as error:
            st.error(f"Something went wrong: {error}")


# Footer
st.divider()

st.caption(
    "AI Resume Analyzer | Built with Python, Streamlit, "
    "PyPDF2, Scikit-learn and Pandas"
)
