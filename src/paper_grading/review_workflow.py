"""教师复核流程。"""


class ReviewWorkflow:
    def collect_review_items(self, report):
        return [result for result in report.question_results if result.needs_review]

