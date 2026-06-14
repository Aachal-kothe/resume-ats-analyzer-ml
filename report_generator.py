def generate_report(
    score,
    similarity_score,
    matched,
    missing,
    recommendations
):

    report = f"""
ATS ANALYSIS REPORT

ATS Score: {score:.2f}%
Similarity Score: {similarity_score:.2f}%

MATCHED SKILLS:
"""

    for skill in matched:
        report += f"\n✓ {skill}"

    report += "\n\nMISSING SKILLS:\n"

    for skill in missing:
        report += f"\n✗ {skill}"

    report += "\n\nRECOMMENDATIONS:\n"

    for rec in recommendations:
        report += f"\n• {rec}"

    return report