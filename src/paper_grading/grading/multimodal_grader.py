"""多模态 rubric 判卷器。"""
from typing import Optional

from paper_grading.multimodal_client import MultimodalClient, MockMultimodalClient
from paper_grading.schemas import Question, ScoreResult


class MultimodalRubricGrader:
    """基于题目图片、学生答案图片和评分标准进行判分。"""

    def __init__(self, client: Optional[MultimodalClient] = None):
        self.client = client or MockMultimodalClient()

    def grade(self, question: Question) -> ScoreResult:
        prompt = self._build_prompt(question)
        image_paths = [question.image_path] if question.image_path else []
        result = self.client.grade_with_image(prompt, image_paths)
        score = max(0.0, min(float(result.get("score", 0)), question.max_score))
        confidence = float(result.get("confidence", 0))
        return ScoreResult(
            question_id=question.id,
            score=score,
            max_score=question.max_score,
            is_correct=score >= question.max_score,
            confidence=confidence,
            evidence=result.get("matched_points", []) + result.get("deductions", []),
            feedback=result.get("feedback", ""),
            needs_review=result.get("needs_review", confidence < 0.75),
            knowledge_points=question.knowledge_points,
            ability_tags=question.ability_tags,
            matched_points=result.get("matched_points", []),
            missing_points=result.get("missing_points", []),
            deductions=result.get("deductions", []),
            recognized_answer=result.get("recognized_answer", ""),
        )

    def _build_prompt(self, question: Question) -> str:
        return f"""你是一名严格阅卷老师。请只根据评分标准打分。

题目ID：{question.id}
题型：{question.type}
题干：{question.question_text}
满分：{question.max_score}
标准答案：{question.correct_answer}
知识点：{question.knowledge_points}
能力标签：{question.ability_tags}
评分标准：
{question.rubric}

请识别学生作答图片，并严格按评分标准输出JSON：
{{
  "recognized_answer": "",
  "score": 0,
  "matched_points": [],
  "missing_points": [],
  "deductions": [],
  "confidence": 0.0,
  "needs_review": false,
  "feedback": ""
}}
"""
