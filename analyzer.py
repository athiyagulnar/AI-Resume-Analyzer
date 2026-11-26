
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Skills our analyzer can identify
SKILLS = [
    "python",
    "java",
    "sql",
    "mysql",
    "html",
    "css",
    "javascript",
    "react",
    "node.js",
    "mongodb",
    "machine learning",
    "artificial intelligence",
    "data analysis",
    "pandas",
    "scikit-learn",
    "selenium",
    "api",
    "git",
    "excel"
]


def find_skills(text):
    """Find known skills in the given text."""

    text = text.lower()
    found_skills = []

    for skill in SKILLS:
        if skill in text:
            found_skills.append(skill)

    return found_skills


def calculate_match(resume_text, job_description):
    """Calculate text similarity between resume and job description."""

    vectorizer = TfidfVectorizer(stop_words="english")

    tfidf_matrix = vectorizer.fit_transform(
        [resume_text, job_description]
    )

    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )[0][0]

    return round(similarity * 100, 2)


def analyze_resume(resume_text, job_description):
    """Analyze resume and compare it with a job description."""

    resume_skills = find_skills(resume_text)
    job_skills = find_skills(job_description)

    # Identify missing skills
    missing_skills = [
        skill for skill in job_skills
        if skill not in resume_skills
    ]

    # Calculate skill match percentage
    if job_skills:
        matched_skills = len(job_skills) - len(missing_skills)

        skill_match = round(
            (matched_skills / len(job_skills)) * 100, 2
        )
    else:
        skill_match = 0

    # Calculate text similarity
    match_score = calculate_match(
        resume_text,
        job_description
    )

    return {
        "resume_skills": resume_skills,
        "job_skills": job_skills,
        "missing_skills": missing_skills,
        "match_score": match_score,
        "skill_match": skill_match
    }
