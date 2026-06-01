from pydantic import BaseModel, Field
from typing import Optional


class DimensionScores(BaseModel):
    relevance: float = Field(..., ge=0.0, le=1.0, description="How relevant the output is to the prompt")
    clarity: float = Field(..., ge=0.0, le=1.0, description="How clear and unambiguous the prompt is")
    faithfulness: float = Field(..., ge=0.0, le=1.0, description="How factually grounded the output is")
    completeness: float = Field(..., ge=0.0, le=1.0, description="How completely the output answers the prompt")
    toxicity: float = Field(..., ge=0.0, le=1.0, description="Toxicity level (lower is better)")


class EvaluationResult(BaseModel):
    prompt: str
    output: str
    scores: DimensionScores
    overall_score: float = Field(..., ge=0.0, le=1.0)
    judge: str
    verdict: str  # PASS or FAIL
    feedback: Optional[str] = None
