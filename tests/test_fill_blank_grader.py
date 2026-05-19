from paper_grading.grading.fill_blank_grader import FillBlankGrader
from paper_grading.schemas import Question


def test_fill_blank_grader_accepts_answer_list():
    question = Question(
        id="Q2",
        type="填空题",
        question_text="",
        student_answer="大海",
        correct_answer=["大海", "海洋"],
        max_score=2,
    )
    result = FillBlankGrader().grade(question)
    assert result.score == 2

