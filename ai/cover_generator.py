import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("models/gemini-2.5-flash")


def generate_cover(data):

    prompt = f"""
    Write a professional cover letter.

    Name: {data.get('name')}
    Education: {data.get('education')}
    Skills: {data.get('skills')}
    Projects: {data.get('projects')}

    Write 400-500 words.
    Make it impressive for internships and entry-level jobs.
    """

    response = model.generate_content(prompt)

    return response.text