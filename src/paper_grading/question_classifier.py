"""题型识别。"""


class QuestionClassifier:
    def classify(self, question_type: str, question_text: str = "") -> str:
        if "选择" in question_type:
            return "objective"
        if "判断" in question_type:
            return "objective"
        if "填空" in question_type:
            return "fill_blank"
        if "简答" in question_type:
            return "chinese_short_answer"
        if "数学" in question_type or "步骤" in question_type:
            return "math_step"
        if "作图" in question_type:
            return "drawing"
        return "unknown"

