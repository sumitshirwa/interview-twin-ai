
from app.services.ai_engine import generate_content


def evaluate_answer(question, answer):

    prompt = f"""
You are an expert technical interviewer.

Evaluate the candidate's answer.

Question:
{question}

Answer:
{answer}

Provide:

1. Score out of 10
2. Strengths
3. Weaknesses
4. Suggestions for improvement

Format:

Score: X/10

Strengths:
- ...

Weaknesses:
- ...

Suggestions:
- ...
"""

    try:
        response = generate_content(prompt)

        return {
            "evaluation": response
        }

    except Exception as e:
        print(f"Evaluation Error: {e}")

        return {
            "evaluation": """
Score: N/A

Strengths:
- Evaluation could not be completed.

Weaknesses:
- AI service is temporarily unavailable.

Suggestions:
- Please try again later.
"""
        }
