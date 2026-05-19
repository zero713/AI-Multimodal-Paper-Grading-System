"""评分器基类。"""
from abc import ABC, abstractmethod

from paper_grading.schemas import Question, ScoreResult


class BaseGrader(ABC):
    @abstractmethod
    def grade(self, question: Question) -> ScoreResult:
        raise NotImplementedError

