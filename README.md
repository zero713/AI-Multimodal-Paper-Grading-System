# AI多模态智能判卷系统

> 面向正常考试试卷的多模态识别、严格按评分标准判分、知识点诊断与复习建议系统。

## 项目定位

本项目对应《项目评审报告》中的项目二，但第一版就以 **多模态大模型判卷** 为核心能力。

系统不只针对阅读题，而是面向常规考试试卷，支持：

- 选择题、判断题
- 填空题
- 语文/英语/科学等问答题
- 数学解答题、步骤题
- 作图题、图表题

关键原则：

1. 每道题必须有标准答案、评分标准、知识点标签作为知识库依据。
2. 多模态模型不能自由打分，必须严格依据 rubric 给分。
3. 每题输出得分、扣分点、证据、置信度和复核建议。
4. 最终按整张试卷分析知识点掌握情况，输出总体评价、查漏补缺建议和复习建议。

## 第一版目标

第一版就支持图片/PDF 试卷输入：

```text
试卷图片/PDF
  ↓
试卷模板/答案与评分标准知识库
  ↓
多模态识别每道题作答内容
  ↓
按 rubric 逐题评分
  ↓
生成整卷报告、知识点掌握分析、复习建议
```

OCR 可以作为辅助，但不能作为唯一识别方式。对于手写字、公式、图形、潦草答案等 OCR 不稳定场景，优先使用多模态大模型结合题目、答案、评分标准直接判读。

## 项目结构

```text
AI-Multimodal-Paper-Grading-System/
├── README.md
├── pyproject.toml
├── docs/
│   ├── feasibility.md
│   ├── technical_route.md
│   ├── architecture.md
│   ├── data_contract.md
│   ├── multimodal_model_integration.md
│   └── roadmap.md
├── src/
│   └── paper_grading/
│       ├── config.py
│       ├── schemas.py
│       ├── ingestion.py
│       ├── multimodal_client.py
│       ├── paper_splitter.py
│       ├── answer_extractor.py
│       ├── rubric_store.py
│       ├── grading/
│       │   ├── multimodal_grader.py
│       │   ├── objective_grader.py
│       │   ├── fill_blank_grader.py
│       │   ├── chinese_short_answer_grader.py
│       │   ├── math_step_grader.py
│       │   └── drawing_grader.py
│       ├── knowledge_analyzer.py
│       ├── feedback.py
│       ├── review_workflow.py
│       ├── pipeline.py
│       └── exporters.py
├── scripts/
│   ├── grade_sample.py
│   └── validate_paper_schema.py
└── data/
    ├── input/
    ├── output/
    ├── rubrics/
    └── samples/
```

## 最小运行示例

当前代码先提供结构化样例跑通评分和知识点分析，后续接入真实图片/PDF：

```bash
python3 scripts/grade_sample.py \
  --input data/samples/sample_paper.json \
  --output data/output/sample_grading_result.json
```
