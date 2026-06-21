import os
from dotenv import load_dotenv
from google import genai

load_dotenv()



model = genai.GenerativeModel("gemini-2.5-flash")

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
