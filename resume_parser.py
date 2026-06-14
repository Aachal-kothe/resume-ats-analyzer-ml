import pdfplumber
from skill_extractor import extract_skills
from matcher import calculate_ats_score
from jd_parser import read_job_description
from similarity import calculate_similarity


def extract_resume_text(pdf_path):

    text = ""

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text


if __name__ == "__main__":

    # Read Resume
    pdf_file = "data/resume.pdf"
    resume_text = extract_resume_text(pdf_file)

    # Extract Resume Skills
    skills = extract_skills(resume_text)

    print("\nDetected Skills:\n")

    for skill in skills:
        print("✓", skill)

    # Read Job Description
    jd_text = read_job_description("data/job_description.txt")

    # Extract JD Skills
    jd_skills = extract_skills(jd_text)

    similarity_score = calculate_similarity(
        resume_text,
        jd_text
    )

    # Calculate ATS Score
    score, matched, missing = calculate_ats_score(
        skills,
        jd_skills
    )

    print("\nATS SCORE:")
    print(f"{score:.2f}%")

    print("\nSIMILARITY SCORE:")
    print(f"{similarity_score:.2f}%")

    print("\nMatched Skills:")
    for skill in matched:
        print("✓", skill)

    print("\nMissing Skills:")
    for skill in missing:
        print("✗", skill)