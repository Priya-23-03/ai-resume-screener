import streamlit as st
from resume_parser import extract_text_from_pdf
from matcher import get_match_score, get_missing_keywords

# Page config
st.set_page_config(page_title="AI Resume Screener", page_icon="🤖")

# Title
st.title("🤖 AI Resume Screener")
st.write("Upload your resume and paste the job description to see how well you match!")

# Upload Resume
st.subheader("📄 Upload Your Resume (PDF)")
uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")

# Job Description
st.subheader("📋 Paste Job Description")
jd_text = st.text_area("Paste the job description here", height=200)

# Analyze Button
if st.button("🔍 Analyze Resume"):
    if uploaded_file is None:
        st.warning("Please upload a resume!")
    elif jd_text.strip() == "":
        st.warning("Please paste a job description!")
    else:
        with st.spinner("Analyzing your resume..."):

            # Extract text
            resume_text = extract_text_from_pdf(uploaded_file)

            # Get match score
            score = get_match_score(resume_text, jd_text)

            # Get missing keywords
            missing = get_missing_keywords(resume_text, jd_text)

        # Show Results
        st.subheader("📊 Results")

        # Score with color
        if score >= 70:
            st.success(f"✅ Match Score: {score}%")
        elif score >= 40:
            st.warning(f"⚠️ Match Score: {score}%")
        else:
            st.error(f"❌ Match Score: {score}%")

        # Progress bar
        st.progress(int(score))

        # Missing keywords
        st.subheader("🔑 Missing Keywords from Your Resume")
        if missing:
            cols = st.columns(4)
            for i, keyword in enumerate(missing[:20]):
                cols[i % 4].markdown(f"- `{keyword}`")
        else:
            st.success("Great! Your resume covers all key terms!")

        # Tips
        st.subheader("💡 Tips to Improve")
        st.info("""
        1. Add missing keywords naturally into your resume
        2. Match the exact terms used in the job description
        3. Highlight relevant skills and experience
        4. Keep your resume to 1-2 pages
        """)