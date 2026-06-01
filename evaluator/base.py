import os
from dotenv import load_dotenv
from .schema import EvaluationResult, DimensionScores
from .scorer import compute_overall_score
from .gemini_judge import evaluate_with_gemini
from .openai_judge import evaluate_with_openai

load_dotenv()


class PromptEvaluator:
    def __init__(self, judge: str = None, pass_threshold: float = None):
        self.judge = judge or os.getenv("DEFAULT_JUDGE", "gemini")
        self.pass_threshold = pass_threshold or float(os.getenv("PASS_THRESHOLD", 0.75))

    def evaluate(self, prompt: str, output: str) -> EvaluationResult:
        if self.judge == "gemini":
            scores, feedback = evaluate_with_gemini(prompt, output)
        elif self.judge == "openai":
            scores, feedback = evaluate_with_openai(prompt, output)
        else:
            raise ValueError(f"Unsupported judge: {self.judge}. Choose 'gemini' or 'openai'.")

        overall = compute_overall_score(scores)
        verdict = "PASS" if overall >= self.pass_threshold else "FAIL"

        return EvaluationResult(
            prompt=prompt,
            output=output,
            scores=scores,
            overall_score=overall,
            judge=self.judge,
            verdict=verdict,
            feedback=feedback,
        )

    def batch_evaluate(self, items: list[dict]) -> list[dict]:
        results = []
        for item in items:
            result = self.evaluate(item["prompt"], item["output"])
            results.append(result.model_dump())
        return results
