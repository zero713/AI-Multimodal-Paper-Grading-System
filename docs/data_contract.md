# 数据契约

## 1. 试卷输入

```json
{
  "paper_id": "P0001",
  "student_id": "S0001",
  "subject": "数学",
  "grade": "五年级",
  "image_paths": ["data/input/P0001_page1.jpg"],
  "template_id": "T_MATH_G5_UNIT3"
}
```

## 2. 试卷模板

```json
{
  "template_id": "T_MATH_G5_UNIT3",
  "paper_id": "P0001",
  "pages": [
    {
      "page_index": 0,
      "width": 1654,
      "height": 2339,
      "questions": [
        {
          "question_id": "Q1",
          "question_bbox": [100, 200, 1400, 360],
          "answer_bbox": [100, 360, 1400, 520]
        }
      ]
    }
  ]
}
```

## 3. 评分标准知识库

```json
{
  "paper_id": "P0001",
  "questions": [
    {
      "question_id": "Q1",
      "subject": "数学",
      "grade": "五年级",
      "question_type": "数学解答题",
      "question_text": "解方程：2x + 3 = 9",
      "max_score": 6,
      "standard_answer": "x = 3",
      "rubric": {
        "scoring_points": [
          {
            "id": "P1",
            "description": "等式两边同时减3，得到2x=6",
            "score": 2,
            "acceptable_expressions": ["2x=6", "2x + 3 - 3 = 9 - 3"]
          },
          {
            "id": "P2",
            "description": "等式两边同时除以2，得到x=3",
            "score": 2,
            "acceptable_expressions": ["x=3"]
          },
          {
            "id": "P3",
            "description": "书写规范，过程完整",
            "score": 2
          }
        ],
        "deduction_rules": [
          {"condition": "最终答案错误但过程部分正确", "max_score": 4},
          {"condition": "只有答案无过程", "max_score": 2}
        ]
      },
      "knowledge_points": ["方程", "等式性质"],
      "ability_tags": ["运算能力", "推理能力"]
    }
  ]
}
```

## 4. 单题评分输出

```json
{
  "question_id": "Q1",
  "recognized_answer": "2x=6，所以x=3",
  "score": 6,
  "max_score": 6,
  "matched_points": ["P1", "P2", "P3"],
  "missing_points": [],
  "deductions": [],
  "confidence": 0.92,
  "needs_review": false,
  "feedback": "过程完整，答案正确。"
}
```

## 5. 整卷分析输出

```json
{
  "paper_id": "P0001",
  "student_id": "S0001",
  "total_score": 86,
  "max_score": 100,
  "knowledge_mastery": [
    {
      "knowledge_point": "方程",
      "score": 14,
      "max_score": 20,
      "mastery_level": "基本掌握",
      "weakness": "移项和等式变形不稳定"
    }
  ],
  "overall_feedback": "基础题掌握较好，方程步骤题需要加强过程书写。",
  "review_suggestions": ["复习等式性质", "每天练习3道方程步骤题"]
}
```

