from paper_grading.grading.objective_grader import ObjectiveGrader
from paper_grading.schemas import Question


def test_objective_grader_correct():
    question = Question(
        id="Q1",
        type="选择题",
        question_text="",
        student_answer="A",
        correct_answer="A",
        max_score=2,
    )
    result = ObjectiveGrader().grade(question)
    assert result.score == 2

