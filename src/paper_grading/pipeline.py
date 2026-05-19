"""评分流水线。"""
from .config import Settings
from .knowledge_analyzer import KnowledgeAnalyzer
from .question_classifier import QuestionClassifier
from .rubric_store import RubricStore
from .schemas import GradingReport
from .grading.multimodal_grader import MultimodalRubricGrader
from .grading.objective_grader import ObjectiveGrader
from .grading.fill_blank_grader import FillBlankGrader
from .grading.chinese_short_answer_grader import ChineseShortAnswerGrader
from .grading.math_step_grader import MathStepGrader
from .grading.drawing_grader import DrawingGrader


class GradingPipeline:
    def __init__(self, settings=None, rubric_store=None, use_multimodal: bool = False):
        self.settings = settings or Settings()
        self.rubric_store = rubric_store or RubricStore()
        self.use_multimodal = use_multimodal
        self.classifier = QuestionClassifier()
        self.knowledge_analyzer = KnowledgeAnalyzer()
        self.graders = {
            "multimodal": MultimodalRubricGrader(),
            "objective": ObjectiveGrader(),
            "fill_blank": FillBlankGrader(),
            "chinese_short_answer": ChineseShortAnswerGrader(),
            "math_step": MathStepGrader(),
            "drawing": DrawingGrader(),
        }

    def grade(self, paper) -> GradingReport:
        results = []
        for question in paper.questions:
            self.rubric_store.enrich_question(paper.paper_id, question)
            category = self.classifier.classify(question.type, question.question_text)
            if self.use_multimodal and category != "objective":
                grader = self.graders["multimodal"]
            else:
                grader = self.graders.get(category, self.graders["chinese_short_answer"])
            result = grader.grade(question)
            result.knowledge_points = result.knowledge_points or question.knowledge_points
            result.ability_tags = result.ability_tags or question.ability_tags
            if result.confidence < self.settings.review_confidence_threshold:
                result.needs_review = True
            results.append(result)

        total_score = sum(result.score for result in results)
        max_score = sum(result.max_score for result in results)
        knowledge_mastery, overall_feedback, review_suggestions = self.knowledge_analyzer.analyze(results)
        return GradingReport(
            paper_id=paper.paper_id,
            student_id=paper.student_id,
            total_score=total_score,
            max_score=max_score,
            needs_review=any(result.needs_review for result in results),
            question_results=results,
            knowledge_mastery=knowledge_mastery,
            overall_feedback=overall_feedback,
            review_suggestions=review_suggestions,
        )
