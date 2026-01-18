import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

def run_prompt(prompt_text, model="gpt-3.5-turbo"):
    response = openai.ChatCompletion.create(
        model=model,
        messages=[
            {"role": "user", "content": prompt_text}
        ],
        temperature=0.3
    )
    return response["choices"][0]["message"]["content"]
