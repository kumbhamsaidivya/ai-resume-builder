import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("models/gemini-2.5-flash")


def generate_resume(data):

    prompt = f"""
    Create a professional ATS-friendly resume.

    Name: {data.get('name')}
    Email: {data.get('email')}
    Education: {data.get('education')}
    Skills: {data.get('skills')}
    Projects: {data.get('projects')}

    Include:

    1. Professional Summary
    2. Technical Skills
    3. Projects with descriptions
    4. Education
    5. Strengths
    6. Career Objective

    Make it detailed and professional.
    """

    response = model.generate_content(prompt)

    return response.text