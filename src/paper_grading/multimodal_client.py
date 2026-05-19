"""多模态模型客户端接口。"""


class MultimodalClient:
    """真实实现应接入 MiniMax/OpenAI/其他多模态模型。"""

    def grade_with_image(self, prompt: str, image_paths: list[str]) -> dict:
        raise NotImplementedError("Multimodal model integration is required for image grading")


class MockMultimodalClient(MultimodalClient):
    """本地样例客户端，用于无模型时跑通流程。"""

    def grade_with_image(self, prompt: str, image_paths: list[str]) -> dict:
        return {
            "recognized_answer": "",
            "score": 0,
            "confidence": 0.0,
            "matched_points": [],
            "missing_points": [],
            "deductions": ["未接入真实多模态模型"],
            "feedback": "需要接入多模态模型或人工复核",
            "needs_review": True,
        }

