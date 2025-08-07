feedback_prompt_template = """
You are a resume reviewer. Analyze the resume below and match it with the job description. Provide feedback in this format:
1. Strengths
2. Weaknesses
3. Suggestions
4. Score out of 10

Resume:
\"\"\"
{resume}
\"\"\"

Job Description:
\"\"\"
{job}
\"\"\"
"""

resume_prompt_template = """
Create a professional resume using the following information:

Name: {name}
Target Role: {role}
Skills: {skills}
Experience: {experience}
Education: {education}

Format it clearly and professionally.
"""
