# 多模态模型接入说明

## 1. 模型职责

多模态模型第一版就是核心判卷能力，用于解决 OCR 无法稳定识别的问题。

模型输入：

- 题目区域图片
- 学生作答区域图片
- 题干文本
- 标准答案
- 评分标准 rubric
- 知识点标签

模型输出必须是结构化 JSON：

```json
{
  "recognized_answer": "学生作答识别结果",
  "score": 4,
  "matched_points": ["P1", "P2"],
  "missing_points": ["P3"],
  "deductions": ["过程书写不完整，扣2分"],
  "confidence": 0.86,
  "needs_review": false,
  "feedback": "等式变形正确，但过程说明略简略。"
}
```

## 2. 严格约束

- 模型不得超出 `max_score`
- 模型不得自行发明评分标准
- 模型必须引用 rubric 中的得分点或扣分规则
- 置信度低于阈值必须 `needs_review=true`
- 如果图片模糊、答案区域缺失或无法判断，必须进入复核

## 3. 当前代码入口

当前多模态判卷入口：

- `src/paper_grading/multimodal_client.py`
- `src/paper_grading/grading/multimodal_grader.py`

本地默认使用 `MockMultimodalClient`，真实接入时替换 `grade_with_image()` 方法即可。

## 4. 后续接入建议

可接入模型：

- MiniMax 多模态模型
- OpenAI 视觉模型
- 其他支持图像输入的多模态大模型

接入时应做：

1. 图片转 base64 或上传获得 file id
2. 将 rubric 与图片一起发送给模型
3. 强制 JSON 输出
4. 程序侧二次校验分数、字段和置信度
5. 失败或异常时进入教师复核

