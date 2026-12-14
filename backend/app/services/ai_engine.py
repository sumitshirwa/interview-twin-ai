
import os
from google import genai

MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

def generate_content(prompt):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY is not configured")

    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response")

    return response.text


def generate_questions(resume_text):

    fallback_questions = [
        "Tell me about yourself.",
        "Walk me through your resume.",
        "What was your most challenging project?",
        "Which technologies are you most comfortable with?",
        "Explain a technical problem you solved recently.",
        "How do you handle tight deadlines?",
        "What are your strengths and weaknesses?",
        "Why should we hire you?"
    ]

    prompt = f"""
Generate exactly 8 interview questions based on this resume.

Return only the questions, one per line.

Resume:
{resume_text}
"""

    try:
        response = generate_content(prompt)

        questions = [
            line.strip()
            for line in response.splitlines()
            if line.strip()
        ]

        return questions if questions else fallback_questions

    except Exception as e:
        print(f"Gemini Error: {e}")
        return fallback_questions
