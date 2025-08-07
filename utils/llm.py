import os
import google.generativeai as genai
from dotenv import load_dotenv
from .prompts import feedback_prompt_template, resume_prompt_template

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-pro")

def get_resume_feedback(resume_text, job_description):
    prompt = feedback_prompt_template.format(resume=resume_text, job=job_description)
    response = model.generate_content(prompt)
    return response.text

def generate_resume(name, role, skills, experience, education):
    prompt = resume_prompt_template.format(
        name=name, role=role, skills=skills,
        experience=experience, education=education
    )
    response = model.generate_content(prompt)
    return response.text
