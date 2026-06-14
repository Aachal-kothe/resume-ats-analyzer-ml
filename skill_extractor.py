import re

skills_db = [
    "python",
    "sql",
    "snowflake",
    "power bi",
    "machine learning",
    "tensorflow",
    "scikit-learn",
    "nlp",
    "postgresql",
    "mongodb",
    "git",
    "github",
    "pandas",
    "numpy",
    "streamlit",
    "data engineering",
    "data warehousing",
    "etl",
    "powerbi"
]


def extract_skills(text):

    text = text.lower()

    found_skills = []

    for skill in skills_db:
        if re.search(r'\b' + re.escape(skill) + r'\b', text):
            found_skills.append(skill)

    return sorted(set(found_skills))