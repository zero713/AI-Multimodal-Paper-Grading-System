"""结构化试卷读取。"""
import json

from .schemas import Paper, Question


def load_paper_json(path: str) -> Paper:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    questions = [
        Question(
            id=item["id"],
            type=item["type"],
            question_text=item.get("question_text", ""),
            student_answer=item.get("student_answer", ""),
            correct_answer=item.get("correct_answer"),
            rubric=item.get("rubric", {}),
            max_score=float(item.get("max_score") or item.get("rubric", {}).get("max_score", 0)),
            knowledge_points=item.get("knowledge_points", []),
            ability_tags=item.get("ability_tags", []),
            image_path=item.get("image_path"),
        )
        for item in data.get("questions", [])
    ]
    return Paper(
        paper_id=data["paper_id"],
        student_id=data["student_id"],
        subject=data.get("subject", ""),
        questions=questions,
    )
