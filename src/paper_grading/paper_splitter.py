"""试卷图片切分接口。"""


class PaperSplitter:
    """第一版建议基于模板坐标切分每题区域。"""

    def split(self, paper_input: dict, template: dict) -> list[dict]:
        question_regions = []
        for page in template.get("pages", []):
            for item in page.get("questions", []):
                question_regions.append({
                    "question_id": item["question_id"],
                    "page_index": page.get("page_index", 0),
                    "question_bbox": item.get("question_bbox"),
                    "answer_bbox": item.get("answer_bbox"),
                    "image_path": paper_input.get("image_paths", [None])[page.get("page_index", 0)],
                })
        return question_regions

