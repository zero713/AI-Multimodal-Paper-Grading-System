"""反馈生成。"""


class FeedbackGenerator:
    def summarize(self, results) -> str:
        weak_items = [r.question_id for r in results if r.needs_review or not r.is_correct]
        if not weak_items:
            return "本次答题整体表现良好。"
        return f"需要重点关注题目: {', '.join(weak_items)}"

