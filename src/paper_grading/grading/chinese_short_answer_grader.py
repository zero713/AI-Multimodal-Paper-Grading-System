"""语文简答题评分器。"""
from .base import BaseGrader
from paper_grading.schemas import Question, ScoreResult


class ChineseShortAnswerGrader(BaseGrader):
    def grade(self, question: Question) -> ScoreResult:
        answer = str(question.student_answer)
        points = question.rubric.get("points", [])
        max_score = float(question.rubric.get("max_score", question.max_score))
        score = 0.0
        evidence = []
        missing = []

        for point in points:
            key = point.get("key", "")
            aliases = point.get("aliases", [])
            weight = float(point.get("weight", 0))
            candidates = [key] + aliases
            if any(candidate and candidate in answer for candidate in candidates):
                score += weight
                evidence.append(f"命中要点: {key}")
            else:
                missing.append(key)

        confidence = 0.9 if not missing else 0.72
        return ScoreResult(
            question_id=question.id,
            score=min(score, max_score),
            max_score=max_score,
            is_correct=score >= max_score,
            confidence=confidence,
            evidence=evidence + [f"缺失要点: {item}" for item in missing],
            feedback="; ".join(evidence) if evidence else "未命中主要答案要点",
            needs_review=confidence < 0.75,
            knowledge_points=question.knowledge_points,
            ability_tags=question.ability_tags,
            matched_points=evidence,
            missing_points=missing,
            recognized_answer=answer,
        )
