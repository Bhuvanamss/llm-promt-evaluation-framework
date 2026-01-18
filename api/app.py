from fastapi import FastAPI
from pydantic import BaseModel
from runners.model_runner import run_prompt
from evaluators.semantic_eval import semantic_similarity
from evaluators.rule_eval import rule_based_eval
from evaluators.llm_judge import llm_judge_score
from regression.comparator import detect_regression

app = FastAPI(title="LLM Prompt Evaluation API")

class EvalRequest(BaseModel):
    prompt_text: str
    rules: dict

@app.post("/evaluate")
def evaluate_prompt(req: EvalRequest):
    baseline_output = run_prompt(req.prompt_text)
    new_output = run_prompt(req.prompt_text)

    semantic = semantic_similarity(baseline_output, new_output)
    rules_result = rule_based_eval(new_output, req.rules)

    baseline_judge = llm_judge_score(req.prompt_text, baseline_output)
    new_judge = llm_judge_score(req.prompt_text, new_output)

    regression = detect_regression(
        semantic,
        semantic,
        baseline_judge,
        new_judge
    )

    return {
        "semantic_score": semantic,
        "rule_results": rules_result,
        "baseline_judge": baseline_judge,
        "new_judge": new_judge,
        "regression_detected": regression
    }
