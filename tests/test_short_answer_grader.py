from paper_grading.grading.chinese_short_answer_grader import ChineseShortAnswerGrader
from paper_grading.schemas import Question


def test_short_answer_grader_scores_points():
    question = Question(
        id="Q3",
        type="简答题",
        question_text="",
        student_answer="小溪流坚持目标，流向大海。",
        max_score=6,
        rubric={
            "max_score": 6,
            "points": [
                {"key": "坚持", "weight": 3},
                {"key": "目标", "weight": 1.5},
                {"key": "大海", "weight": 1.5},
            ],
        },
    )
    result = ChineseShortAnswerGrader().grade(question)
    assert result.score == 6

