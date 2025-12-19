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
