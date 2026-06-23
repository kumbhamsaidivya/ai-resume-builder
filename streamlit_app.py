import streamlit as st
from ai.resume_generator import generate_resume
from ai.cover_generator import generate_cover

# Page Configuration
st.set_page_config(
    page_title="AI Resume Builder",
    page_icon="📄",
    layout="wide"
)

# Title
st.title("📄 AI Resume Builder")
st.write("Generate ATS-Friendly Resumes and Cover Letters using Gemini AI")

# Input Fields
name = st.text_input("Full Name", key="name_input")

# Using text_area for email because your text_input was not capturing value
email = st.text_area("Email Address", key="email_input")

education = st.text_area(
    "Education",
    placeholder="B.Tech CSE, XYZ College, CGPA..."
)

skills = st.text_area(
    "Skills",
    placeholder="Python, Java, SQL, Machine Learning..."
)

projects = st.text_area(
    "Projects",
    placeholder="Project Name - Description"
)

# Debug Information
st.write("Name Entered:", name)
st.write("Email Entered:", email)

# Generate Button
if st.button("Generate Resume & Cover Letter"):

    if name.strip() == "":
        st.error("Please enter your Name.")
    elif email.strip() == "":
        st.error("Please enter your Email.")
    else:

        data = {
            "name": name.strip(),
            "email": email.strip(),
            "education": education.strip(),
            "skills": skills.strip(),
            "projects": projects.strip()
        }

        try:
            with st.spinner("Generating Resume..."):
                resume = generate_resume(data)

            with st.spinner("Generating Cover Letter..."):
                cover = generate_cover(data)

            st.success("Generated Successfully!")

            st.subheader("📄 Generated Resume")
            st.write(resume)

            st.subheader("✉️ Generated Cover Letter")
            st.write(cover)

        except Exception as e:
            st.error(f"Error: {e}")