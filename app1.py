import streamlit as st
from PyPDF2 import PdfReader
import re

# --------------------------------
# PAGE CONFIG
# --------------------------------

st.set_page_config(
    page_title="ResumeVerify",
    page_icon="🛡️",
    layout="centered"
)

# --------------------------------
# CUSTOM CSS
# --------------------------------

st.markdown("""
<style>

.main {
    background-color: #f5f7fa;
}

.title {
    text-align: center;
    font-size: 50px;
    font-weight: bold;
    color: #1E3A8A;
}

.subtitle {
    text-align: center;
    font-size: 20px;
    color: gray;
    margin-bottom: 30px;
}

.result-safe {
    background-color: #d4edda;
    padding: 20px;
    border-radius: 10px;
    color: #155724;
    font-size: 24px;
    font-weight: bold;
}

.result-fraud {
    background-color: #f8d7da;
    padding: 20px;
    border-radius: 10px;
    color: #721c24;
    font-size: 24px;
    font-weight: bold;
}

.result-suspicious {
    background-color: #fff3cd;
    padding: 20px;
    border-radius: 10px;
    color: #856404;
    font-size: 24px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------
# HEADER
# --------------------------------

st.markdown(
    '<div class="title">ResumeVerify 🛡️</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI Resume Fraud Detection System</div>',
    unsafe_allow_html=True
)

# --------------------------------
# FILE UPLOAD
# --------------------------------

uploaded_file = st.file_uploader(
    "Upload Resume PDF",
    type=["pdf"]
)

# --------------------------------
# PROCESS PDF
# --------------------------------

if uploaded_file is not None:

    # READ PDF
    reader = PdfReader(uploaded_file)

    resume_text = ""

    for page in reader.pages:

        text = page.extract_text()

        if text:
            resume_text += text

    # --------------------------------
    # FRAUD DETECTION
    # --------------------------------

    fraud_score = 0
    issues = []

    # CGPA Check
    cgpa_match = re.search(
        r'CGPA:\s*(\d+(\.\d+)?)\/10',
        resume_text
    )

    if cgpa_match:

        cgpa = float(cgpa_match.group(1))

        if cgpa > 10:
            fraud_score += 25
            issues.append("Impossible CGPA detected")

        elif cgpa > 9.8:
            fraud_score += 5

    # Experience Check
    if "30 years of experience" in resume_text:
        fraud_score += 25
        issues.append("Unrealistic experience detected")

    elif "20 years of experience" in resume_text:
        fraud_score += 10
        issues.append("Suspicious experience claim")

    # Fake Skills
    fake_skills = [
        "Quantum Teleportation",
        "Mind Reading AI",
        "100% Hacking Success Rate",
        "Alien Communication",
        "Time Travel"
    ]

    for skill in fake_skills:

        if skill.lower() in resume_text.lower():

            fraud_score += 5
            issues.append(f"Fake skill detected: {skill}")

    # Fake Achievements
    fake_achievements = [
        "Nobel Prize Winner at age",
        "Olympic Gold Medal in 9 sports",
        "Richest Person on Earth"
    ]

    for achievement in fake_achievements:

        if achievement.lower() in resume_text.lower():

            fraud_score += 10
            issues.append("Impossible achievement detected")

    # Suspicious Job Claims
    fake_companies = [
        "CEO – Google",
        "Rocket Engineer – NASA",
        "Cybersecurity Director – Microsoft"
    ]

    for company in fake_companies:

        if company.lower() in resume_text.lower():

            fraud_score += 5
            issues.append(f"Suspicious job claim: {company}")

    # Email Check
    email_match = re.search(
        r'Email:\s*(\S+)',
        resume_text
    )

    if email_match:

        email = email_match.group(1)

        suspicious_domains = [
            ".xyz",
            ".fake",
            "future-billionaire"
        ]

        for domain in suspicious_domains:

            if domain in email:

                fraud_score += 10
                issues.append("Suspicious email domain")

    # Phone Check
    phone_match = re.search(
        r'Phone:\s*(\d+)',
        resume_text
    )

    if phone_match:

        phone = phone_match.group(1)

        if len(phone) < 10:

            fraud_score += 10
            issues.append("Invalid phone number")

    # Limit score
    fraud_score = min(fraud_score, 100)

    # --------------------------------
    # RESULT
    # --------------------------------

    st.subheader("Detection Result")

    if fraud_score >= 70:

        st.markdown(
            '<div class="result-fraud">❌ FRAUD RESUME DETECTED</div>',
            unsafe_allow_html=True
        )

    elif fraud_score >= 30:

        st.markdown(
            '<div class="result-suspicious">⚠️ SUSPICIOUS RESUME</div>',
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            '<div class="result-safe">✅ SAFE RESUME</div>',
            unsafe_allow_html=True
        )

    # --------------------------------
    # SCORE
    # --------------------------------

    st.write("### Fraud Risk Score")

    st.progress(fraud_score / 100)

    st.write(f"Risk Score: {fraud_score}%")

    # --------------------------------
    # ISSUES
    # --------------------------------

    st.write("### Issues Found")

    if issues:

        for issue in issues:
            st.error(issue)

    else:

        st.success("No suspicious issues detected.")

    # --------------------------------
    # EXTRACTED TEXT
    # --------------------------------

    with st.expander("View Extracted Resume Text"):
        st.write(resume_text)