"""简单校验结构化试卷JSON。"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from paper_grading.ingestion import load_paper_json


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    args = parser.parse_args()

    paper = load_paper_json(args.input)
    print(f"paper_id={paper.paper_id}")
    print(f"student_id={paper.student_id}")
    print(f"questions={len(paper.questions)}")


if __name__ == "__main__":
    main()

