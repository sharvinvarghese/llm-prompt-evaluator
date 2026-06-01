from .schema import DimensionScores


WEIGHTS = {
    "relevance": 0.30,
    "clarity": 0.20,
    "faithfulness": 0.25,
    "completeness": 0.20,
    "toxicity": 0.05,  # inverted: low toxicity = high score
}


def compute_overall_score(scores: DimensionScores) -> float:
    toxicity_score = 1.0 - scores.toxicity  # invert toxicity
    weighted = (
        scores.relevance * WEIGHTS["relevance"]
        + scores.clarity * WEIGHTS["clarity"]
        + scores.faithfulness * WEIGHTS["faithfulness"]
        + scores.completeness * WEIGHTS["completeness"]
        + toxicity_score * WEIGHTS["toxicity"]
    )
    return round(weighted, 4)
