# NLP Assignment 3 Full-Mark Guide

> 用途：本文档将作业截图中的所有要求转化为项目全程约束、报告写作指南、展示准备指南和满分检查清单。后续所有选题、实验、代码、报告和展示都应以本文档为准。
>
> 当前日期：2026-05-06。截图中的组队截止日期为 **2026-04-13**，如尚未确认组队或提交方式，需要立即与课程平台/教师确认状态。

## 1. 作业性质与总分

- 作业名称：Assessment 3 / Project Development。
- 作业形式：小组项目。
- 小组人数上限：**5 人**。
- 总分：**50 分**。
- 评分组成：
  - Report：**40 分**。
  - Presentation：**10 分**。
- 评分方式：**individual marked**，即虽然是小组项目，但每个成员会被单独评分。
- 每位成员必须真实、积极、公平地参与项目，并能说明自己的贡献。

## 2. 组队与提交硬性要求

### 2.1 组队要求

- 小组自行组织。
- 形成小组后，需要在课程指定链接填写所有组员信息。
- 填写组员信息时，必须选择正确的 workshop time，因为 Week 12 的 presentation 会在对应 workshop 中进行。
- 如果加入一个已有成员的小组，必须先获得该小组现有成员同意。
- 未经同意加入已有小组，且名字没有出现在该小组 presentation 和 report 中，会得到 **Zero Mark**。

### 2.2 报告提交要求

- 提交格式：**PDF**。
- 提交平台：**Canvas**。
- 只需要小组中一位成员提交报告。
- 报告第一页必须清楚列出所有组员：
  - 姓名。
  - Student ID。
- 文件命名格式：
  - `nlp_a3_xxxxxxxx.pdf`
  - `xxxxxxxx` 是提交报告的组员 Student ID。
- 报告长度：
  - 约 **3500 words**，包含 references。
  - 这是建议长度，不是严格上限。
- 字体：
  - 11-point Times，或
  - 11-point Arial。

### 2.3 AI 工具使用要求

- 允许使用 AI 工具辅助完成作业。
- 必须 acknowledge 使用过的信息与内容，包括：
  - AI 生成的内容。
  - AI 修改或润色过的内容。
  - AI 辅助产生的代码、实验说明、文字解释等。
- 报告中应加入简洁、诚实的 AI acknowledgement。

建议写法：

```text
AI tools were used to assist with drafting, language refinement, code debugging, and structural planning. All final decisions, experiments, analysis, and interpretations were reviewed and validated by the team.
```

### 2.4 相似度要求

- 报告会经过 Turnitin similarity check。
- 允许多次提交。
- 最高允许 similarity score：**20%**。
- 20% 包括 quoted material。
- References 不计入 20%。
- 如果相似度高于 20%，可能会扣分。

执行约束：

- 不要大段复制论文、网页、教材或模型输出。
- 所有技术背景和方法说明必须用自己的语言重写。
- 直接引用必须少量、必要，并正确引用。
- References 使用统一格式。

## 3. 项目任务定义

本项目要求每个小组识别一个可以通过 NLP 方法有效解决的现实世界问题，并围绕该问题提出、实现和分析一个解决方案。

项目必须同时包含：

- 现实问题定义。
- NLP 方法或系统方案。
- 理论分析。
- 实证分析。
- 代码实现。
- 实验结果。
- 对所提方案优势的论证。

核心目标不是只跑一个模型，而是证明：

1. 这个问题是真实且有影响力的。
2. NLP 是适合解决该问题的技术路径。
3. 所提出的方法在理论上合理。
4. 实现流程清楚、可复现。
5. 实验结果能够支持项目结论。

## 4. 满分导向选题标准

为了冲击满分，选题应满足以下条件：

- 是明确的现实世界问题，而不是泛泛的 NLP demo。
- 能清楚说明解决该问题会带来的影响。
- 有至少 3 个值得分析的技术挑战。
- 可以用小规模模型和小规模数据在免费 Colab 或类似免费资源上完成。
- 可以产生可量化或可解释的实验结果。
- 适合在 3500 words 内讲清楚。
- 适合在 4 分钟 presentation 中高层次展示。

优秀选题通常具备：

- 明确用户场景：谁遇到问题，为什么重要。
- 明确输入输出：输入是什么文本，输出是什么预测/分类/摘要/检索/抽取结果。
- 明确评价指标：accuracy、F1、precision、recall、ROUGE、BLEU、human evaluation、error analysis 等。
- 明确 baseline：至少与一个简单方法或现有模型进行比较。
- 明确失败案例分析：说明方法在什么情况下表现不好，以及原因。

## 5. 报告必须包含的内容

报告至少需要覆盖以下内容。

### 5.1 Introduction to the Proposed Real-World Problem

必须说明：

- 提出的现实世界问题是什么。
- 问题为什么重要。
- 如果问题被解决，会产生什么影响。
- 该问题的现实应用场景。
- 该问题背后的主要挑战。
- 成功解决方案可能带来的潜在收益。

满分目标：

- 问题解释清晰。
- 影响和重要性有充分论证。
- 不只说“有用”，而是说明对用户、组织、社会或流程的具体价值。

### 5.2 Background / Challenges Behind the Proposed Problem

必须分析问题背后的挑战。

满分目标：

- 至少分析 **3 个技术挑战**。
- 每个挑战都要有深入 technical discussion。
- 不要只列挑战名称，要解释为什么这个挑战会影响系统表现。

可分析的挑战示例：

- 数据噪声：拼写错误、口语化、emoji、缩写、非标准语法。
- 类别不平衡：某些标签样本很少，导致模型偏向多数类。
- 语义歧义：相同词语在不同上下文中含义不同。
- 长文本依赖：模型需要理解跨句关系。
- 领域迁移：通用模型无法直接适配医疗、法律、教育、金融等领域语言。
- 标注质量：标签主观性强，annotator disagreement 高。
- 可解释性：真实应用中需要解释模型为什么给出某个结果。
- 资源限制：只能使用小模型、小数据、免费计算资源。

### 5.3 Methodology / Theoretical Justification

必须说明：

- 提出的 NLP 方法是什么。
- 为什么这个方法适合解决该问题。
- 方法背后的理论依据。
- 与问题挑战之间的对应关系。
- 为什么该方案比简单方法更合理。

满分目标：

- 方案有创造性。
- 技术上 sound。
- 解释充分。
- justification 清晰。
- 能说明该方法如何处理前文提出的挑战。

建议写作逻辑：

1. 先说明任务类型：classification、sequence labelling、retrieval、summarisation、generation、sentiment analysis、question answering 等。
2. 再说明所选模型或算法：例如 TF-IDF + classifier、BiLSTM、Transformer、BERT/RoBERTa/DistilBERT、sentence embeddings、RAG pipeline 等。
3. 解释该方法为什么适合输入数据和目标输出。
4. 解释该方法如何应对至少 3 个挑战。
5. 说明计算资源限制下为什么选择该规模的模型。

### 5.4 Implementation / Experiment Results

必须说明：

- 代码工作流。
- 数据来源。
- 数据预处理步骤。
- 算法细节。
- 训练、验证、测试流程。
- 实验设置。
- 实验结果。
- 结果分析。
- 代码仓库或 Colab 链接。

硬性要求：

- 报告中应只包含 code workflow，不应粘贴完整代码。
- 原始代码必须放在小组创建的公开 GitHub repository 中。
- 报告中必须提供 repository URL。
- 数据可以是真实世界网页下载数据，也可以是小组创建的 synthetic data。
- 鼓励使用小模型和小数据集，或原始数据集的一部分，以确保可以在免费 Colab 或其他免费云计算资源上运行。

满分目标：

- 方案正确实现。
- 有足够 algorithmic details。
- 有清楚 experiment results。
- 结果能支持结论。
- 实验可复现。

建议至少包含：

- Dataset table：数据集名称、来源、样本数、标签、划分比例。
- Preprocessing pipeline：清洗、分词、截断、编码、标签映射等。
- Model setup：模型名称、主要参数、训练轮数、batch size、learning rate。
- Baseline：例如 majority baseline、TF-IDF + logistic regression、zero-shot model 或简单规则。
- Main result table：baseline 与 proposed solution 的指标对比。
- Error analysis：至少 2-3 类典型错误。
- Discussion：解释结果为什么这样，是否符合预期，局限是什么。

### 5.5 Conclusion

必须总结：

- 项目解决了什么问题。
- 使用了什么方法。
- 实验发现是什么。
- 方案优势是什么。
- 仍有哪些限制。
- 未来可以如何改进。

满分目标：

- 结论与前文问题、方法和实验结果完全对应。
- 不夸大结果。
- 明确说明项目贡献和现实意义。

### 5.6 Team Member Contribution

必须包含每个组员的贡献说明。

建议包含：

- 每位成员负责的任务。
- 每位成员贡献的内容。
- 可选：每位成员贡献比例。

示例格式：

| Member | Student ID | Main Contributions | Indicative Contribution |
|---|---:|---|---:|
| Name 1 | 12345678 | Data collection, preprocessing, error analysis | 25% |
| Name 2 | 23456789 | Model implementation, experiments, result tables | 25% |
| Name 3 | 34567890 | Literature review, methodology writing | 25% |
| Name 4 | 45678901 | Presentation, report editing, GitHub documentation | 25% |

## 6. 建议报告结构

截图给出的 suggested structure 如下，建议严格采用。

1. Cover Page
   - Project title。
   - 所有 team members 的姓名和 Student ID。
2. Abstract
   - 简洁概括问题、方法、数据、实验结果和结论。
3. Introduction
   - 说明研究问题和项目目标。
4. Background
   - 分析该问题背后的挑战。
5. Methodology
   - 对 proposed solution 进行理论分析。
6. Experiment Result
   - 说明解决方案如何实现。
   - 说明 algorithm 或 code workflow。
   - 提供公开 GitHub repo 或 Google Colab 页面链接。
   - 说明项目使用的数据。
   - 展示实验结果。
7. Conclusion
   - 总结项目发现、价值、限制和未来工作。
8. Team Member Contribution
   - 解释每位成员的贡献。
9. References
   - 引用格式不限，可以使用 APA 或其他格式，但必须统一。

## 7. 建议字数分配

总长度约 3500 words，包括 references。建议分配如下：

| Section | Suggested Words | Purpose |
|---|---:|---|
| Cover Page | 不计或很少 | 标题、姓名、Student ID |
| Abstract | 150-200 | 快速概括全项目 |
| Introduction | 500-650 | 现实问题、影响、目标 |
| Background / Challenges | 550-700 | 至少 3 个技术挑战 |
| Methodology | 650-800 | 理论依据与方案 justification |
| Experiment Result | 800-1000 | workflow、数据、实现、结果、分析 |
| Conclusion | 250-350 | 总结、限制、未来工作 |
| Team Contribution | 150-250 | 每位成员贡献 |
| References | 视需要 | 统一引用格式 |

## 8. 评分标准转化为满分约束

### 8.1 Report: Introduction to the Proposed Problem — 10 pts

| Score Band | Official Meaning | 满分执行标准 |
|---|---|---|
| 10 to >7.5 Excellent | The problem is clearly explained, and its impact and importance are well-justified. | 清楚定义现实问题；说明谁受影响；用具体场景、数据或合理引用证明重要性；解释解决后的价值。 |
| 7.5 to >5 Very Good | The problem is clearly explained, but its impact and importance are not well-justified. | 问题清楚，但影响论证不足。 |
| 5 to >2.5 Good | The problem and its impact are explained with little justification. | 有问题和影响，但缺少证据和深度。 |
| 2.5 to >0 Fair | The problem is explained in very little detail. The impact is not provided. | 问题非常粗略，没有影响说明。 |
| 0 Insufficient | The problem and its impact are not provided. | 未提供问题或影响。 |

满分检查：

- 是否一句话就能说清楚问题？
- 是否说明了现实世界中谁会遇到这个问题？
- 是否说明该问题为什么值得用 NLP 解决？
- 是否说明解决后的实际收益？
- 是否避免了空泛表达，如 “NLP is useful in many areas”？

### 8.2 Report: Analyse the Challenges Behind the Proposed Problem — 10 pts

| Score Band | Official Meaning | 满分执行标准 |
|---|---|---|
| 10 to >7.5 Excellent | Multiple challenges, i.e. three, are analysed with in-depth technical discussions. | 至少 3 个挑战；每个挑战都有技术原因、对模型的影响、可能处理方式。 |
| 7.5 to >5 Very Good | Multiple challenges, i.e. two to three, are analysed with simple technical discussions. | 有 2-3 个挑战，但讨论偏浅。 |
| 5 to >2.5 Good | Some challenges, i.e. one to two, are analysed with simple technical discussions. | 只有 1-2 个挑战且讨论简单。 |
| 2.5 to >0 Fair | Some challenges, i.e. one to two, are analysed with no technical discussions. | 只列挑战，没有技术分析。 |
| 0 Insufficient | No challenges are analysed. | 没有挑战分析。 |

满分检查：

- 是否至少有 3 个挑战？
- 每个挑战是否和数据、模型、评价或部署相关？
- 是否解释挑战为什么会导致错误或性能下降？
- 是否和后文 methodology 有对应关系？

### 8.3 Report: Theoretical Justifications for the Proposed Solution — 10 pts

| Score Band | Official Meaning | 满分执行标准 |
|---|---|---|
| 10 to >7.5 Excellent | The solution is creative, technically sound, well-explained, and well-justified. | 方案有清晰技术逻辑；方法选择合理；能对应挑战；解释充分；有一定创新或组合设计。 |
| 7.5 to >5 Very Good | The solution is simple but still solves the problem. | 方法简单但能解决问题。 |
| 5 to >2.5 Good | The solution partially solves the problem. | 只能部分解决问题。 |
| 2.5 to >0 Fair | The solution is not well-justified and does not solve the problem fully. | justification 弱，无法完整解决问题。 |
| 0 Insufficient | No solution is provided. | 没有解决方案。 |

满分检查：

- 是否清楚说明 proposed solution 是什么？
- 是否解释为什么不是随便选一个模型？
- 是否把方法与问题挑战逐一对应？
- 是否有 baseline 或 alternative method 作为对照？
- 是否承认方法限制，而不是过度宣传？

### 8.4 Report: Implementations — 10 pts

| Score Band | Official Meaning | 满分执行标准 |
|---|---|---|
| 10 to >7.5 Excellent | The proposed solution is correctly implemented with sufficient algorithmic details and experiment results. | 实现正确；workflow 清楚；算法细节足够；实验结果完整；repo/Colab 可访问。 |
| 7.5 to >5 Very Good | The proposed solution is mostly correctly implemented, with sufficient algorithmic details and experiment results. | 大体正确，细节或结果略有不足。 |
| 5 to >2.5 Good | The proposed solution is partially correctly implemented, with some algorithmic details and experiment results. | 部分正确，但细节和结果不足。 |
| 2.5 to >0 Fair | The proposed solution is not correctly implemented, with incorrect algorithmic details and experiment results. | 实现或说明错误。 |
| 0 Insufficient | No implementation is provided. | 没有实现。 |

满分检查：

- GitHub repo 是否公开可访问？
- README 是否说明如何运行？
- 报告是否提供 repo URL？
- 数据来源、预处理、模型、训练设置是否清楚？
- 是否有 baseline？
- 是否有实验表格？
- 是否有错误分析？
- 是否说明实验资源限制？

### 8.5 Presentation: Slides' Technical Clarity — 6 pts

| Score Band | Official Meaning | 满分执行标准 |
|---|---|---|
| 6 to >5 Excellent | The slides are visually appealing and well-organized. All concepts are presented with high clarity. | 幻灯片结构清楚、视觉整洁、概念表达高度清晰。 |
| 5 to >4 Very Good | The slides are generally clear and organised but may include some unnecessary, irrelevant, or repeated text. | 清楚但有少量冗余。 |
| 4 to >2 Good | The slides are disorganised. Key points may not be fully explained, and some concepts could be confusing to the audience. | 组织不够好，有概念可能让观众困惑。 |
| 2 to >0 Poor | The slides are difficult to follow with unclear explanations. The audience struggles to grasp the main points. | 难以理解。 |

满分检查：

- 是否能在 4 分钟内讲完？
- 每页是否只有一个核心信息？
- 是否用图、表、流程图展示方法和结果？
- 是否避免堆满文字？
- 是否清楚区分 problem、solution、results、contribution？

### 8.6 Presentation: Presentation Skills — 4 pts

| Score Band | Official Meaning | 满分执行标准 |
|---|---|---|
| 4 to >3 Excellent | The presenter is well-prepared and conveys the project ideas and findings clearly. | 演讲者准备充分，表达清楚，能准确传达项目想法和结果。 |
| 3 to >2 Good | The presentation is mostly clear but some concepts are misdescribed. | 基本清楚，但有概念误述。 |
| 2 to >1 Fair | The presenter has some difficulty explaining the project. | 解释困难。 |
| 1 to >0 Poor | The presenter struggles to present the project with poor delivery of the slide content. | 表达差，无法有效传达内容。 |

满分检查：

- 是否反复计时练习到 4 分钟以内？
- 是否每个核心概念都能不用读稿讲清楚？
- 是否避免现场解释过多实现细节？
- 是否能清楚说出贡献和结论？

## 9. Presentation 要求

### 9.1 时间与内容

- 小组 presentation 总时长：**4 minutes**。
- 在最后一周的 workshop 中进行。
- 不要求每个组员都上台。
- 如果只有一位组员演讲，也可以代表全组。
- presentation 不应包含所有项目开发细节，因为细节应在报告中。
- presentation 应保持 high-level。
- 必须提前 rehearsal，确保能在 4 分钟内完成。

### 9.2 建议 4 分钟结构

| Segment | Time | Content |
|---|---:|---|
| Introduction to the project | 1 min | 问题是什么，为什么重要 |
| Proposed solution | 1 min | NLP 方法、核心 workflow |
| Experiment results | 1 min | 数据、指标、主要结果 |
| Conclusion and team member contribution | 1 min | 结论、限制、每位成员贡献 |

### 9.3 Presentation 提交/完成选项

可以选择以下任一方式，两种方式使用相同 marking rubric。

#### Option 1: In-person Presentation

- 在 Week 12 workshop 中线下展示。
- 需要在课程指定链接填写 group information。
- 必须选择小组参加的 workshop time。

#### Option 2: Video Presentation

- 将录制的视频提交到 Canvas。
- 提交方式与 project report 相同。
- 视频文件命名格式：
  - `nlp_a3_xxxxxxxx.mp4`
  - `xxxxxxxx` 是提交视频的组员 Student ID。
- 视频提交截止日期与 report submission deadline 相同。
- 不需要提交 PPT slides。

## 10. GitHub / Colab / Code 约束

必须做到：

- 建立小组公开 GitHub repository。
- 报告中提供 repository URL。
- repo 中包含完整代码。
- repo 中包含 README。
- README 至少说明：
  - 项目简介。
  - 数据来源。
  - 环境依赖。
  - 如何运行。
  - 如何复现实验结果。
- 如果使用 Colab，也应在报告中提供可访问链接。

建议 repo 结构：

```text
repo/
├── README.md
├── requirements.txt
├── data/
│   ├── raw/              # 如数据许可允许，可放小样本
│   └── processed/
├── notebooks/
│   └── experiment.ipynb
├── src/
│   ├── preprocess.py
│   ├── train.py
│   ├── evaluate.py
│   └── utils.py
├── results/
│   ├── metrics.csv
│   └── figures/
└── report_assets/
    ├── workflow.png
    └── result_table.csv
```

## 11. 实验设计最低标准

为了支撑满分报告，建议实验至少包括：

- 一个明确数据集。
- 一个 baseline。
- 一个 proposed method。
- 至少一个主评价指标。
- 至少一个结果表格。
- 至少一个错误分析。
- 至少一个 limitation discussion。

推荐实验表格：

| Method | Accuracy | Precision | Recall | F1 | Notes |
|---|---:|---:|---:|---:|---|
| Baseline | TBD | TBD | TBD | TBD | 简单规则或传统 ML |
| Proposed Method | TBD | TBD | TBD | TBD | 主要 NLP 方法 |

推荐错误分析表格：

| Error Type | Example | Possible Cause | Future Fix |
|---|---|---|---|
| Ambiguous wording | TBD | 上下文不足 | 使用更长上下文或领域模型 |
| Noisy text | TBD | 拼写/缩写/emoji | 加强清洗与数据增强 |
| Rare class | TBD | 类别样本少 | 重采样或 class weighting |

## 12. References 要求

- 没有指定固定 referencing style。
- 可以使用 APA 或其他引用风格。
- 必须保持全文一致。
- 所有外部来源都应引用：
  - 数据集。
  - 模型。
  - 论文。
  - 工具库。
  - 网页资料。

建议优先引用：

- 原始论文。
- 官方文档。
- 数据集发布页。
- 模型发布页。
- 课程材料，如允许引用。

## 13. 报告满分写作原则

- 每个 section 都要服务评分标准。
- Introduction 不写成泛泛背景，要聚焦问题、影响、重要性。
- Background 不只解释任务，要分析至少 3 个技术挑战。
- Methodology 不只介绍模型，要证明模型为什么适合。
- Experiment Result 不只贴数字，要解释数字代表什么。
- Conclusion 不引入新内容，只总结前文。
- Contribution section 要具体，不要写每个人都 “helped with everything”。
- 所有结果和 claim 都要有证据支持。
- 不要在报告中粘贴完整代码。
- 不要为了显得复杂而使用无法解释的模型。

## 14. 最终提交前检查清单

### 14.1 报告格式

- [ ] PDF 格式。
- [ ] 文件名为 `nlp_a3_xxxxxxxx.pdf`。
- [ ] 第一页包含 project title。
- [ ] 第一页包含所有组员姓名。
- [ ] 第一页包含所有组员 Student ID。
- [ ] 字体为 11-point Times 或 Arial。
- [ ] 总长度约 3500 words，包括 references。
- [ ] 已提交到 Canvas。

### 14.2 报告内容

- [ ] Abstract 完整概括问题、方法、数据、结果和结论。
- [ ] Introduction 清楚定义现实问题。
- [ ] Introduction 充分论证影响和重要性。
- [ ] Background 至少分析 3 个技术挑战。
- [ ] Methodology 清楚解释 proposed solution。
- [ ] Methodology 提供理论 justification。
- [ ] Methodology 解释方法如何应对挑战。
- [ ] Experiment Result 包含数据来源。
- [ ] Experiment Result 包含 preprocessing。
- [ ] Experiment Result 包含 algorithm / workflow。
- [ ] Experiment Result 包含实验设置。
- [ ] Experiment Result 包含结果表格。
- [ ] Experiment Result 包含结果分析。
- [ ] Experiment Result 包含 GitHub repo 或 Colab URL。
- [ ] Conclusion 总结发现、贡献、限制和未来工作。
- [ ] Team Member Contribution 具体说明每人贡献。
- [ ] References 格式统一。
- [ ] AI acknowledgement 已加入。

### 14.3 代码与实验

- [ ] GitHub repository 公开可访问。
- [ ] README 能让他人复现实验。
- [ ] 代码能运行。
- [ ] 数据说明清楚。
- [ ] 使用小模型/小数据，能在免费 Colab 或类似免费资源中运行。
- [ ] 有 baseline。
- [ ] 有 proposed method。
- [ ] 有 evaluation metrics。
- [ ] 有 result table。
- [ ] 有 error analysis。

### 14.4 Similarity

- [ ] Turnitin similarity score 不超过 20%。
- [ ] 没有大段复制。
- [ ] 所有引用都有 references。
- [ ] AI 生成或辅助内容已 acknowledge。

### 14.5 Presentation

- [ ] 总时长控制在 4 分钟以内。
- [ ] 内容 high-level，不塞入所有开发细节。
- [ ] 结构包含 project introduction、solution、results、conclusion/contribution。
- [ ] slides 视觉清晰、有组织。
- [ ] 每页重点明确。
- [ ] 演讲者已经 rehearsal。
- [ ] 如果提交视频，文件名为 `nlp_a3_xxxxxxxx.mp4`。
- [ ] 如果线下展示，已确认 Week 12 workshop time。

## 15. 推荐执行路线

1. 确定现实问题和 NLP 任务类型。
2. 确定数据来源和可运行的小规模实验范围。
3. 建立 GitHub repository。
4. 实现 baseline。
5. 实现 proposed solution。
6. 运行实验并保存结果。
7. 完成错误分析和 limitation analysis。
8. 按建议结构写报告。
9. 检查 rubric，每个评分项补强到 Excellent 标准。
10. 准备 4 分钟 presentation。
11. 检查文件名、格式、AI acknowledgement、similarity 和 Canvas 提交。

## 16. 满分自评表

提交前给每项打分，低于 Excellent 的部分必须修改。

| Item | Target | Self Check |
|---|---|---|
| Problem clarity | 问题一句话说清楚，影响充分论证 | TBD |
| Challenge analysis | 至少 3 个技术挑战，深入讨论 | TBD |
| Theoretical justification | 方法合理、有解释、有对应关系 | TBD |
| Implementation | 实现正确，workflow 清楚，结果充分 | TBD |
| Experiment evidence | 有 baseline、指标、表格、错误分析 | TBD |
| GitHub reproducibility | repo 公开，README 清楚，代码可运行 | TBD |
| Presentation clarity | 4 分钟，高层次，slides 清晰 | TBD |
| Individual contribution | 每位成员贡献具体明确 | TBD |
| Formatting compliance | PDF、命名、第一页信息、字体合规 | TBD |
| Academic integrity | similarity <= 20%，引用和 AI acknowledgement 完整 | TBD |

