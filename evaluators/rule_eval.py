def rule_based_eval(output_text, rules):
    results = {}

    bullets = [line for line in output_text.split("\n") if line.strip().startswith("-")]
    results["bullet_count"] = len(bullets)
    results["bullet_pass"] = len(bullets) <= rules.get("max_bullets", 999)

    results["length_pass"] = len(output_text) >= rules.get("min_length", 0)

    results["pass"] = all([
        results["bullet_pass"],
        results["length_pass"]
    ])

    return results
