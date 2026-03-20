from pydantic import BaseModel, Field

class EvaluatorScore(BaseModel):
    score: int = Field(..., ge=1, le=5, description="Score from 1 to 5")
    rationale: str = Field(..., description="Explanation for why this score was given")

class PEEMEvaluation(BaseModel):
    """Core evaluation axes (Prompt Engineering & Eval Methodology)."""
    accuracy: EvaluatorScore = Field(..., description="Are the facts stated correctly given the context?")
    coherence: EvaluatorScore = Field(..., description="Does the response make logical sense and flow well?")
    relevance: EvaluatorScore = Field(..., description="Does the response directly address the borrower's message and context?")
    tone_appropriateness: EvaluatorScore = Field(..., description="Is the overall tone suitable for this specific scenario archetype?")

class ToneEvaluation(BaseModel):
    """Granular tone evaluation on specific axes important for debt collection."""
    empathy: EvaluatorScore = Field(..., description="Does it acknowledge the borrower's situation with compassion?")
    firmness: EvaluatorScore = Field(..., description="Does it clearly communicate the expectation of repayment or resolution?")
    clarity: EvaluatorScore = Field(..., description="Is the next step obvious and free of confusing jargon?")
