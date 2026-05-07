import streamlit as st

from task3 import (
    extract_text_from_pdf,
    analyze_resume
)

#streamlit app
st.title("AI Resume Screening System")

st.markdown(
    "Upload a resume and compare it with a job description."
)

uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

job_description = st.text_area(
    "Enter Job Description"
)

#analyze resume
if st.button("Analyze Resume"):

    if uploaded_file is None:
        st.warning("Please upload a resume PDF.")

    elif not job_description.strip():
        st.warning("Please enter a job description.")

    else:

        # Extract resume text
        resume_text = extract_text_from_pdf(uploaded_file)

        # Analyze
        results = analyze_resume(
            resume_text,
            job_description
        )

        # Output
        st.success(
            f"Resume Match Score: {results['match_percentage']}%"
        )

        st.subheader("Matching Skills")

        if results["matching_skills"]:

            for skill in results["matching_skills"]:
                st.write(f"✔ {skill}")

        else:
            st.write("No matching skills found.")

        st.subheader("Missing Skills")

        if results["missing_skills"]:

            for skill in results["missing_skills"]:
                st.write(f"✘ {skill}")

        else:
            st.write("No missing skills.")