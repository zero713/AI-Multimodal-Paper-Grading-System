"""评分报告导出。"""
import json
from dataclasses import asdict
from pathlib import Path


def export_report(path: str, report) -> None:
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(asdict(report), f, ensure_ascii=False, indent=2)

