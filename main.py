import json
from runners.model_runner import run_prompt
from evaluators.semantic_eval import semantic_similarity
from evaluators.rule_eval import rule_based_eval
from regression.comparator import detect_regression
from reports.report_generator import generate_report
from evaluators.llm_judge import llm_judge_score

# Load prompt
with open("prompts/baseline.json") as f:
    prompt_data = json.load(f)

prompt_text = prompt_data["prompt_text"]
rules = prompt_data["expected_behavior"]

# Run model twice (baseline vs new)
baseline_output = run_prompt(prompt_text)
new_output = run_prompt(prompt_text)

semantic_score = semantic_similarity(baseline_output, new_output)
rule_results = rule_based_eval(new_output, rules)

baseline_judge = llm_judge_score(prompt_text, baseline_output)
new_judge = llm_judge_score(prompt_text, new_output)

regression = detect_regression(
    semantic_score,
    semantic_score,
    baseline_judge,
    new_judge
)

report = {
    "prompt_id": prompt_data["prompt_id"],
    "semantic_score": semantic_score,
    "rule_results": rule_results,
    "baseline_judge": baseline_judge,
    "new_judge": new_judge,
    "regression_detected": regression
}

print(report)
