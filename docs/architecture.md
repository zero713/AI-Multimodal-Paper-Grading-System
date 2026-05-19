# 项目架构

## 1. 总体架构

```text
Input Layer
  试卷图片 / PDF / 扫描件

Knowledge Layer
  题目库
  标准答案库
  评分标准库
  知识点标签库

Perception Layer
  Paper Splitter
  Multimodal Recognition
  OCR Fallback

Grading Layer
  Multimodal Grader
  Rubric Validator
  Specialized Graders

Analysis Layer
  Knowledge Analyzer
  Error Pattern Analyzer
  Review Workflow

Output Layer
  单题评分
  整卷报告
  知识点掌握情况
  复习建议
```

## 2. 核心数据流

```text
PaperImage
  + PaperTemplate
  + RubricStore
  ↓
QuestionCrop[]
  ↓
QuestionGradingContext[]
  ↓
MultimodalGrader
  ↓
QuestionScoreResult[]
  ↓
KnowledgeAnalyzer
  ↓
PaperGradingReport
```

## 3. 关键模块

### Paper Splitter

将整张试卷切分为每道题的图像区域。

第一版建议使用模板坐标：

- 稳定
- 不依赖复杂版面识别
- 更适合学校固定试卷格式

### Rubric Store

这是系统可靠性的核心。

每道题必须有评分标准，否则不能自动判分，只能进入人工复核。

### Multimodal Grader

多模态模型输入：

- 题目区域图片
- 学生答案区域图片
- 题干文本
- 标准答案
- 评分标准
- 知识点标签

输出：

- 识别到的学生答案
- 得分
- 命中得分点
- 缺失得分点
- 扣分原因
- 置信度
- 是否需要复核

### Knowledge Analyzer

按知识点、题型、能力维度做聚合分析：

- 掌握良好
- 基本掌握
- 薄弱
- 严重薄弱

并生成：

- 查漏补缺建议
- 复习优先级
- 推荐练习方向

## 4. 设计原则

- 多模态识别优先，不依赖 OCR 单点准确性
- rubric 是评分依据，不允许模型自由发挥
- 每个分数都要有证据
- 低置信度必须复核
- 结果服务于教学诊断，而不只是给分

