def detect_regression(
    baseline_semantic,
    new_semantic,
    baseline_judge,
    new_judge,
    semantic_threshold=0.75,
    judge_drop=1
):
    if new_semantic < semantic_threshold:
        return True

    if new_semantic < baseline_semantic - 0.05:
        return True

    if new_judge <= baseline_judge - judge_drop:
        return True

    return False

