"""选择/判断题评分器。"""
from .base import BaseGrader
from paper_grading.schemas import Question, ScoreResult


class ObjectiveGrader(BaseGrader):
    def grade(self, question: Question) -> ScoreResult:
        student = str(question.student_answer).strip().upper()
        correct = str(question.correct_answer).strip().upper()
        is_correct = student == correct
        score = question.max_score if is_correct else 0
        return ScoreResult(
            question_id=question.id,
            score=score,
            max_score=question.max_score,
            is_correct=is_correct,
            confidence=1.0,
            evidence=[f"学生答案={student}", f"标准答案={correct}"],
            feedback="回答正确" if is_correct else f"正确答案是 {correct}",
            needs_review=False,
            knowledge_points=question.knowledge_points,
            ability_tags=question.ability_tags,
            recognized_answer=student,
        )
