import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

JUDGE_PROMPT = """
You are an evaluator for LLM responses.

Rate the following response from 1 to 5 based on:
1. Accuracy
2. Completeness
3. Following instructions

Only return a single integer between 1 and 5.

PROMPT:
{prompt}

RESPONSE:
{response}
"""

def llm_judge_score(prompt_text, model_output, model="gpt-3.5-turbo"):
    prompt = JUDGE_PROMPT.format(
        prompt=prompt_text,
        response=model_output
    )

    resp = openai.ChatCompletion.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    score_text = resp["choices"][0]["message"]["content"].strip()
    try:
        return int(score_text)
    except ValueError:
        return 0
