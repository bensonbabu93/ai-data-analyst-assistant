import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()


client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_insight(question, result):

    prompt = f"""
You are a data analyst.

A user asked the following question about a dataset:

{question}

The computed result from the dataset is:

{result}

Explain the insight clearly in 2-3 sentences so that a non-technical person can understand it.
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content