"""填空题评分器。"""
from .base import BaseGrader
from paper_grading.schemas import Question, ScoreResult


class FillBlankGrader(BaseGrader):
    def grade(self, question: Question) -> ScoreResult:
        student = str(question.student_answer).strip()
        correct_values = question.correct_answer
        if not isinstance(correct_values, list):
            correct_values = [correct_values]
        normalized_correct = [str(item).strip() for item in correct_values]
        is_correct = student in normalized_correct
        score = question.max_score if is_correct else 0
        return ScoreResult(
            question_id=question.id,
            score=score,
            max_score=question.max_score,
            is_correct=is_correct,
            confidence=0.95 if is_correct else 0.8,
            evidence=[f"学生答案={student}", f"可接受答案={normalized_correct}"],
            feedback="填空正确" if is_correct else "填空答案与标准答案不一致",
            needs_review=not is_correct,
            knowledge_points=question.knowledge_points,
            ability_tags=question.ability_tags,
            recognized_answer=student,
        )
