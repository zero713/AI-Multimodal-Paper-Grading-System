"""核心数据结构。"""
from dataclasses import dataclass, field
from typing import Any, Optional


@dataclass
class RubricPoint:
    key: str
    weight: float
    aliases: list[str] = field(default_factory=list)


@dataclass
class Question:
    id: str
    type: str
    question_text: str
    student_answer: Any
    max_score: float
    correct_answer: Optional[Any] = None
    rubric: dict = field(default_factory=dict)
    knowledge_points: list[str] = field(default_factory=list)
    ability_tags: list[str] = field(default_factory=list)
    image_path: Optional[str] = None


@dataclass
class ScoreResult:
    question_id: str
    score: float
    max_score: float
    is_correct: bool
    confidence: float
    evidence: list[str] = field(default_factory=list)
    feedback: str = ""
    needs_review: bool = False
    knowledge_points: list[str] = field(default_factory=list)
    ability_tags: list[str] = field(default_factory=list)
    matched_points: list[str] = field(default_factory=list)
    missing_points: list[str] = field(default_factory=list)
    deductions: list[str] = field(default_factory=list)
    recognized_answer: str = ""


@dataclass
class Paper:
    paper_id: str
    student_id: str
    subject: str
    questions: list[Question]


@dataclass
class GradingReport:
    paper_id: str
    student_id: str
    total_score: float
    max_score: float
    needs_review: bool
    question_results: list[ScoreResult]
    knowledge_mastery: list[dict] = field(default_factory=list)
    overall_feedback: str = ""
    review_suggestions: list[str] = field(default_factory=list)
