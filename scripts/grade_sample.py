"""运行样例评分。"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from paper_grading.exporters import export_report
from paper_grading.ingestion import load_paper_json
from paper_grading.pipeline import GradingPipeline
from paper_grading.rubric_store import RubricStore


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="data/samples/sample_paper.json")
    parser.add_argument("--output", default="data/output/sample_grading_result.json")
    parser.add_argument("--rubric", default="", help="评分标准知识库JSON")
    parser.add_argument("--multimodal", action="store_true", help="非客观题使用多模态判卷器")
    args = parser.parse_args()

    paper = load_paper_json(args.input)
    report = GradingPipeline(
        rubric_store=RubricStore(args.rubric),
        use_multimodal=args.multimodal,
    ).grade(paper)
    export_report(args.output, report)

    print(f"总分: {report.total_score}/{report.max_score}")
    print(f"需要复核: {report.needs_review}")
    print(f"结果已保存到: {args.output}")


if __name__ == "__main__":
    main()
