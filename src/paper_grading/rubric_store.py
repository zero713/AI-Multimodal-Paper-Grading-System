"""评分标准知识库。"""
import json
from pathlib import Path


class RubricStore:
    """按 paper_id + question_id 管理标准答案、评分细则和知识点。"""

    def __init__(self, rubric_path: str = ""):
        self.rubric_path = Path(rubric_path) if rubric_path else None
        self._data = {}
        if self.rubric_path and self.rubric_path.exists():
            with open(self.rubric_path, "r", encoding="utf-8") as f:
                self._data = json.load(f)

    def get_question_rubric(self, paper_id: str, question_id: str) -> dict:
        if not self._data:
            return {}
        if self._data.get("paper_id") != paper_id:
            return {}
        for item in self._data.get("questions", []):
            if item.get("question_id") == question_id:
                return item
        return {}

    def enrich_question(self, paper_id: str, question) -> None:
        item = self.get_question_rubric(paper_id, question.id)
        if not item:
            return
        question.type = item.get("question_type", question.type)
        question.question_text = item.get("question_text", question.question_text)
        question.max_score = float(item.get("max_score", question.max_score))
        question.correct_answer = item.get("standard_answer", question.correct_answer)
        question.rubric = item.get("rubric", question.rubric)
        question.knowledge_points = item.get("knowledge_points", question.knowledge_points)
        question.ability_tags = item.get("ability_tags", question.ability_tags)

