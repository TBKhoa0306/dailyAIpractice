from typing import Any

def rank_clean_experiments(experiments : list[dict[str, Any]], min_acc : float = 0.8, top_k: int = 2) -> list[dict[str, Any]]:
    """This function is filtered, normalized Min-Max and sorted the clean experiments"""
    # Filtered the experiments those "accuracy" >= min_acc and "loss" >= 0 (using dict comprehension)
    valid = [
        exp for exp in experiments
        if exp["accuracy"] >= min_acc and exp["loss"] >= 0
    ]
    if not valid:
        return []

    # Collected the accuracy value and found min, max, and span between min and max
    accs = [exp["accuracy"] for exp in valid]
    min_a, max_a = min(accs), max(accs)
    span = max_a - min_a

    # Calculate scaled_acc of valid experiments
    enriched = []
    for exp in valid:
        new_exp = exp.copy()
        new_exp["scaled_acc"] = round((new_exp["accuracy"] - min_a) / span, 2) if max_a != min_a else 1.0
        enriched.append(new_exp)

    # Sorting the result
    ranked = sorted(enriched, key = lambda item:(-item["accuracy"], item["loss"]))
    return ranked[0:top_k]

# Input
experiments = [
    {"model": "ResNet18", "accuracy": 0.78, "loss": 0.42},
    {"model": "ResNet50", "accuracy": 0.88, "loss": 0.25},
    {"model": "BERT", "accuracy": 0.92, "loss": 0.18},
    {"model": "RoBERTa", "accuracy": 0.92, "loss": 0.15},
    {"model": "CNN", "accuracy": 0.82, "loss": 0.35},
]
top_models = rank_clean_experiments(experiments, min_acc=0.8, top_k=2)
print("Top models:", top_models)
# Verify whether the original data has been altered
print("Original first item unchanged:", experiments[0])