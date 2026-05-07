import PyPDF2
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

#text cleaning
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    return text

#extract text from PDF
def extract_text_from_pdf(pdf_file):

    text = ""

    pdf_reader = PyPDF2.PdfReader(pdf_file)

    for page in pdf_reader.pages:
        text += page.extract_text()

    return text

#skills list - can be expanded based on requirements
skills_list = [
    "python",
    "machine learning",
    "deep learning",
    "sql",
    "power bi",
    "data analysis",
    "nlp",
    "tensorflow",
    "communication",
    "java",
    "c++",
    "html",
    "css",
    "javascript"
]

#extract skills from text
def extract_skills(text):

    found_skills = []

    for skill in skills_list:

        if skill.lower() in text.lower():
            found_skills.append(skill)

    return found_skills

#analyze resume against job description
def analyze_resume(resume_text, job_description):

    # Clean text
    cleaned_resume = clean_text(resume_text)
    cleaned_job = clean_text(job_description)

    # TF-IDF
    documents = [cleaned_resume, cleaned_job]

    vectorizer = TfidfVectorizer()

    tfidf_matrix = vectorizer.fit_transform(documents)

    # Similarity
    similarity_score = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )[0][0]

    match_percentage = round(similarity_score * 100, 2)

    # Skill extraction
    resume_skills = extract_skills(cleaned_resume)
    job_skills = extract_skills(cleaned_job)

    matching_skills = list(
        set(job_skills).intersection(set(resume_skills))
    )

    missing_skills = list(
        set(job_skills) - set(resume_skills)
    )

    return {
        "match_percentage": match_percentage,
        "matching_skills": matching_skills,
        "missing_skills": missing_skills
    }