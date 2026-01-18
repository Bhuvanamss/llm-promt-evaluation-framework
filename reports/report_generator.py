def generate_report(prompt_id, semantic_score, rule_results, regression_flag):
    report = {
        "prompt_id": prompt_id,
        "semantic_score": semantic_score,
        "rule_results": rule_results,
        "regression_detected": regression_flag
    }
    return report
