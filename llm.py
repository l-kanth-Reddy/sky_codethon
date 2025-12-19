from openai import OpenAI

client = OpenAI(
    api_key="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"
)

def generate_questions(role, difficulty):
    prompt = f"""
    Generate 10 interview questions for the role of {role}
    at {difficulty} level.

    For each question provide:
    1. Question
    2. Short model answer (2-3 lines)
    3. Skill tag

    Format clearly.
    """

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content
