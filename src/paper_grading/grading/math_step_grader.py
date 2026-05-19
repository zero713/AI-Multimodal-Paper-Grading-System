"""数学步骤题评分器占位。"""
from .base import BaseGrader
from paper_grading.schemas import Question, ScoreResult


class MathStepGrader(BaseGrader):
    def grade(self, question: Question) -> ScoreResult:
        return ScoreResult(
            question_id=question.id,
            score=0,
            max_score=question.max_score,
            is_correct=False,
            confidence=0.0,
            evidence=["数学步骤题评分将在后续阶段实现"],
            feedback="需要教师复核",
            needs_review=True,
        )

