"""整卷知识点掌握分析。"""
from collections import defaultdict


class KnowledgeAnalyzer:
    def analyze(self, results: list) -> tuple[list[dict], str, list[str]]:
        stats = defaultdict(lambda: {"score": 0.0, "max_score": 0.0, "wrong_questions": []})
        for result in results:
            points = result.knowledge_points or ["未标注知识点"]
            share_score = result.score / len(points)
            share_max = result.max_score / len(points)
            for point in points:
                stats[point]["score"] += share_score
                stats[point]["max_score"] += share_max
                if result.score < result.max_score:
                    stats[point]["wrong_questions"].append(result.question_id)

        mastery = []
        suggestions = []
        for point, item in stats.items():
            rate = item["score"] / item["max_score"] if item["max_score"] else 0
            if rate >= 0.85:
                level = "掌握良好"
            elif rate >= 0.7:
                level = "基本掌握"
                suggestions.append(f"巩固{point}，重点复盘相关错题。")
            elif rate >= 0.5:
                level = "薄弱"
                suggestions.append(f"优先复习{point}，补做基础题和典型题。")
            else:
                level = "严重薄弱"
                suggestions.append(f"系统复习{point}，建议从概念和例题重新梳理。")
            mastery.append({
                "knowledge_point": point,
                "score": round(item["score"], 2),
                "max_score": round(item["max_score"], 2),
                "mastery_rate": round(rate, 4),
                "mastery_level": level,
                "wrong_questions": item["wrong_questions"],
            })

        weak = [item["knowledge_point"] for item in mastery if item["mastery_rate"] < 0.7]
        if weak:
            overall = f"本次试卷存在薄弱知识点：{', '.join(weak)}。"
        else:
            overall = "本次试卷整体掌握较好，建议保持练习节奏。"
        return mastery, overall, suggestions
