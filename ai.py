from groq import Groq
from django.conf import settings
import json
import re

def compare_resumes(text1, text2, role):
    client = Groq(api_key=settings.GROQ_API_KEY)

    prompt = f"""
Compare these two resumes for the role: {role}

Resume 1:
{text1[:2000]}

Resume 2:
{text2[:2000]}

Return ONLY JSON:

{{
 "resume1_score": 0-100,
 "resume2_score": 0-100,
 "resume1_strengths": [],
 "resume2_strengths": [],
 "resume1_weaknesses": [],
 "resume2_weaknesses": [],
 "better_resume": "",
 "improvement_summary": ""
}}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    raw = response.choices[0].message.content.strip()

    raw = re.sub(r"```json", "", raw)
    raw = re.sub(r"```", "", raw)

    return json.loads(raw)