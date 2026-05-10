# Experiment Plan: Disaster Tweet Classification

> Project title: **Emergency Social Media Triage: Detecting Real Disaster Reports from Tweets using Lightweight NLP Models**
>
> 本实验计划书与 [ASSIGNMENT_FULL_MARK_GUIDE.md](ASSIGNMENT_FULL_MARK_GUIDE.md) 对齐，用作本项目从数据处理、模型实现、实验比较、报告写作到展示准备的执行约束。

## 1. Project Overview

本项目研究一个现实世界 NLP 问题：在灾害或紧急事件发生时，社交媒体平台会产生大量短文本信息，但其中很多内容可能只是玩笑、比喻、新闻转述、广告或与灾害关键词无关的表达。人工实时筛选这些信息成本高、速度慢，可能影响救援机构、信息监测系统和公共安全团队对真实灾害信息的响应。

项目目标是构建并比较多种轻量级 NLP 模型，用于判断一条 tweet 是否真的在报告现实灾害。

核心任务：

- 输入：一条英文 tweet。
- 输出：二分类标签。
  - `0`: not a real disaster tweet。
  - `1`: real disaster tweet。
- 任务类型：supervised binary text classification。
- 主研究问题：轻量级 RNN、LSTM、Transformer、TinyBERT 和 DistilBERT 在灾害推文真实性识别任务上的表现有何差异，哪类模型最适合该场景。

## 2. Alignment with Assignment Rubric

| Rubric Criterion | 本项目如何满足 |
|---|---|
| Introduction to the proposed problem, 10 pts | 以灾害应急信息筛选为现实问题，说明社交媒体数据量大、人工监测困难、及时识别真实灾害信息的重要性。 |
| Analyse the challenges, 10 pts | 分析至少 3 个技术挑战：短文本上下文不足、比喻/歧义表达、社交媒体文本噪声、灾害关键词误导、location metadata 不可靠。 |
| Theoretical justifications, 10 pts | 从序列建模、长程依赖、自注意力、预训练上下文表示等角度解释 SimpleRNN、LSTM、Transformer、TinyBERT、DistilBERT 的适用性。 |
| Implementations, 10 pts | 实现 5 个轻量模型，使用统一 8:1:1 stratified split，报告 preprocessing、模型结构、训练设置、评价指标、结果表格和 error analysis。 |
| Presentation slides' technical clarity, 6 pts | 用 4 分钟结构展示问题、方法、结果和贡献，不展示过多代码细节。 |
| Presentation skills, 4 pts | 准备清晰演讲稿，重点解释模型比较结论和实际应用价值。 |

## 3. Dataset

### 3.1 Dataset Choice

使用 Kaggle 数据集：

```text
Natural Language Processing with Disaster Tweets
https://www.kaggle.com/competitions/nlp-getting-started/data
```

该数据集适合本项目，因为：

- 来源易获取，Kaggle 可直接下载。
- 任务天然是二分类文本分类，适合 RNN、LSTM、Transformer 和 BERT 类模型公平比较。
- 数据规模适中，适合轻量模型和免费/本地 GPU 训练。
- 现实问题明确，与灾害监测、社交媒体信息筛选和应急响应相关。

### 3.2 Raw Files

Kaggle 官方文件包括：

| File | Label Available | Usage |
|---|---|---|
| `train.csv` | Yes, contains `target` | 用于本项目的训练、验证和内部测试划分 |
| `test.csv` | No, no `target` | 仅用于 Kaggle submission，可选，不作为报告主结果 |
| `sample_submission.csv` | No | Kaggle 提交格式示例 |

重要说明：

- Kaggle 的 `test.csv` 没有真实标签，因此不能直接计算 Accuracy、Precision、Recall 或 F1。
- 本项目将从带标签的 `train.csv` 中划分 train/validation/internal test。
- 报告中的最终性能以 internal test set 为准。

### 3.3 Dataset Size and Class Distribution

`train.csv` 共约 7,613 条有标签 tweets。

| Label | Meaning | Count | Ratio |
|---|---|---:|---:|
| `0` | non-disaster | 4,342 | 57.0% |
| `1` | real disaster | 3,271 | 43.0% |
| Total | labelled tweets | 7,613 | 100% |

类别比例相对平衡，但仍需使用 stratified split，避免训练集、验证集和测试集的标签比例偏移。

### 3.4 Data Split

固定使用 **8:1:1** 划分：

| Split | Ratio | Approx. Size | Purpose |
|---|---:|---:|---|
| Training set | 80% | about 6,090 | 模型训练 |
| Validation set | 10% | about 761 | 调参、early stopping、选择最佳 checkpoint |
| Internal test set | 10% | about 762 | 最终模型比较与报告结果 |

划分要求：

- 使用 `StratifiedShuffleSplit` 或 `train_test_split(..., stratify=y)`。
- 固定 random seed，例如 `42`。
- internal test set 只在最终评估时使用。
- 不使用 Kaggle 官方 `test.csv` 计算报告指标。

推荐代码逻辑：

```text
Step 1: labelled train.csv -> train 80%, temp 20%
Step 2: temp 20% -> validation 10%, internal test 10%
```

## 4. Real-World Problem Statement

报告中建议使用如下 problem statement：

```text
During emergencies, large volumes of social media posts are generated rapidly, but many posts contain jokes, metaphors, news references, or irrelevant disaster-related keywords. This project aims to compare lightweight RNN, LSTM, Transformer, TinyBERT, and DistilBERT models for classifying whether a tweet reports a real disaster, supporting faster emergency information triage.
```

中文解释：

在灾害发生时，社交媒体中会快速出现大量包含灾害关键词的文本，但这些文本不一定都是真实灾害报告。项目目标是用 NLP 模型自动判断 tweet 是否报告真实灾害，从而辅助应急信息筛选。

## 5. Technical Challenges

报告中至少深入分析以下 4 个挑战，确保达到 Excellent 标准。

### 5.1 Short and Context-Limited Text

Tweets 通常很短，单条文本提供的上下文有限。模型可能难以判断作者是在报告真实事件，还是在表达情绪、转述新闻或使用夸张表达。

影响：

- SimpleRNN 和 LSTM 可能依赖局部词序，难以理解隐含语义。
- 从零训练的 Transformer 数据量较小，可能无法学到足够鲁棒的语义模式。
- BERT 类模型可能因预训练语言知识获得优势。

### 5.2 Metaphor and Semantic Ambiguity

很多灾害词可以被比喻使用，例如：

```text
This exam was a disaster.
My phone is on fire today.
```

这些文本包含灾害关键词，但不代表真实灾害。

影响：

- 关键词匹配或浅层模型容易误判。
- 模型需要理解上下文语义，而不仅是识别关键词。

### 5.3 Noisy Social Media Language

Tweets 可能包含：

- URLs。
- hashtags。
- mentions。
- emoji。
- 缩写。
- 拼写错误。
- 非标准大小写。
- 重复字符。

影响：

- 词表可能变稀疏。
- OOV tokens 增加。
- 传统模型和从零训练模型更容易受影响。
- BERT tokenizer 对 subword 有一定鲁棒性。

### 5.4 Misleading Disaster Keywords and Metadata

数据中包含 `keyword` 和 `location` 字段，但它们可能缺失、不准确或带有噪声。tweet 中出现 `fire`、`storm`、`crash` 等词也不一定代表真实灾害。

影响：

- 如果过度依赖关键词，会产生 false positives。
- 如果 location 缺失，模型不能稳定使用地理信息。
- 本项目主要使用 `text` 字段，metadata 可作为 optional exploratory analysis，不作为主模型输入。

## 6. Models

本项目固定比较 5 个模型。所有模型使用同一数据划分、同一评价指标，并尽量保持训练流程可复现。

### 6.1 Model 1: Embedding + SimpleRNN

模型定位：

- 传统 recurrent sequence model。
- 用作神经网络序列模型 baseline。
- 检验简单循环结构对短文本分类的能力。

建议配置：

| Item | Setting |
|---|---|
| Tokenizer | Keras / torchtext word-level tokenizer |
| Vocabulary size | 10,000 |
| Max sequence length | 64 |
| Embedding dimension | 100 |
| RNN hidden size | 64 |
| Dropout | 0.3 |
| Output layer | Dense / Linear with sigmoid or 2-class softmax |
| Optimizer | Adam |
| Learning rate | 1e-3 |
| Batch size | 64 or 128 |
| Epochs | up to 20 with early stopping |

理论预期：

- 能捕捉基本词序信息。
- 对长距离依赖、噪声和语义歧义较弱。
- 可能低于 LSTM、TinyBERT 和 DistilBERT。

### 6.2 Model 2: Embedding + LSTM

模型定位：

- 改进版 recurrent model。
- 通过 gating mechanism 缓解 SimpleRNN 的梯度衰减和长期依赖问题。

建议配置：

| Item | Setting |
|---|---|
| Tokenizer | 与 SimpleRNN 相同 |
| Vocabulary size | 10,000 |
| Max sequence length | 64 |
| Embedding dimension | 100 |
| LSTM hidden size | 64 |
| Bidirectional | Optional; default use unidirectional for simplicity, or BiLSTM as an extension |
| Dropout | 0.3 |
| Optimizer | Adam |
| Learning rate | 1e-3 |
| Batch size | 64 or 128 |
| Epochs | up to 20 with early stopping |

理论预期：

- 通常应优于 SimpleRNN。
- 对短文本序列依赖有更强建模能力。
- 仍缺少大规模预训练语义知识。

### 6.3 Model 3: Lightweight Transformer Encoder

模型定位：

- 从零训练的小型 Transformer Encoder。
- 用于检验 self-attention 在小数据短文本分类中的表现。

建议配置：

| Item | Setting |
|---|---|
| Tokenizer | 与 RNN/LSTM 相同或单独 word-level tokenizer |
| Vocabulary size | 10,000 |
| Max sequence length | 64 |
| Embedding dimension / d_model | 128 |
| Encoder layers | 2 |
| Attention heads | 4 |
| Feed-forward dimension | 256 |
| Positional encoding | Learnable or sinusoidal |
| Dropout | 0.1-0.3 |
| Pooling | CLS-like first token or mean pooling |
| Optimizer | Adam |
| Learning rate | 1e-3 or 5e-4 |
| Batch size | 64 |
| Epochs | up to 20 with early stopping |

理论预期：

- Self-attention 可以直接建模 token 间全局关系。
- 但由于数据量只有约 7,613 条，从零训练可能不如预训练 BERT 类模型稳定。
- 结果非常适合报告讨论：Transformer architecture 本身强，但 pretraining 对小数据 NLP 任务很关键。

### 6.4 Model 4: huawei-noah/TinyBERT_General_4L_312D

模型定位：

- 轻量级 BERT 类预训练模型。
- 用于测试极轻量 contextual embedding 是否能超过从零训练模型。

模型名：

```text
huawei-noah/TinyBERT_General_4L_312D
```

建议配置：

| Item | Setting |
|---|---|
| Tokenizer | `AutoTokenizer.from_pretrained(...)` |
| Model | `AutoModelForSequenceClassification` |
| Max sequence length | 128 |
| Number of labels | 2 |
| Optimizer | AdamW |
| Learning rate | 2e-5 to 5e-5 |
| Batch size | 32 or 64 |
| Epochs | 3-5 |
| Weight decay | 0.01 |
| Evaluation strategy | per epoch |
| Best checkpoint | based on validation F1 |

理论预期：

- 比从零训练模型更懂上下文语义。
- 比 DistilBERT 更小、更快。
- 可能在性能和效率之间取得较好折中。

### 6.5 Model 5: distilbert/distilbert-base-uncased

模型定位：

- 蒸馏版 BERT。
- 作为较强但仍轻量的 pretrained Transformer baseline。

模型名：

```text
distilbert/distilbert-base-uncased
```

建议配置：

| Item | Setting |
|---|---|
| Tokenizer | `AutoTokenizer.from_pretrained(...)` |
| Model | `AutoModelForSequenceClassification` |
| Max sequence length | 128 |
| Number of labels | 2 |
| Optimizer | AdamW |
| Learning rate | 2e-5 |
| Batch size | 16 or 32 |
| Epochs | 3-5 |
| Weight decay | 0.01 |
| Evaluation strategy | per epoch |
| Best checkpoint | based on validation F1 |

理论预期：

- 可能取得最高 F1。
- 相比 TinyBERT，训练和推理成本更高。
- 有利于讨论 accuracy/F1 与 computational cost 的 trade-off。

## 7. Preprocessing Plan

### 7.1 Common Cleaning for RNN/LSTM/Transformer

对从零训练的模型使用较标准的文本清洗：

- Convert to lowercase。
- Replace URLs with `<URL>` 或删除 URL。
- Replace mentions with `<USER>` 或删除 mentions。
- 保留 hashtag 中的词，例如 `#flood` -> `flood`。
- 去除 HTML entities。
- 处理多余空格。
- 可选择保留基本标点，避免过度清洗导致语义损失。

不建议：

- 不要过度删除停用词，因为短文本中停用词可能对语义有帮助。
- 不要 stemming/lemmatization 作为主流程，除非实验显示有帮助。

### 7.2 Tokenization for RNN/LSTM/Transformer

- 使用 word-level tokenizer。
- 词表大小固定为 10,000。
- 序列长度固定为 64。
- padding: post-padding。
- truncation: post-truncation。
- OOV token: `<UNK>`。

### 7.3 Tokenization for TinyBERT/DistilBERT

BERT 类模型使用各自 pretrained tokenizer，不做过度清洗：

- 可以只做基本空白清理和 URL normalization。
- 保留原始大小写也可以，但因为选用 uncased 模型，tokenizer 会处理大小写。
- max length 固定为 128。
- 使用 attention mask。

原因：

- BERT tokenizer 使用 subword tokenization，对 OOV 和拼写变体更鲁棒。
- 过度清洗可能破坏预训练模型熟悉的输入分布。

## 8. Training Plan

### 8.1 Hardware

目标硬件：

```text
NVIDIA RTX 5500, 24GB VRAM
```

预期：

- 5 个模型均可在本地 GPU 上完成。
- 如果 GPU 环境不可用，可在免费 Colab 上以较小 batch size 跑完。

### 8.2 Reproducibility

固定以下随机种子：

```text
seed = 42
```

需要固定：

- Python random。
- NumPy。
- PyTorch。
- CUDA deterministic settings，如适用。
- sklearn split random state。

建议至少保存：

- `splits/train.csv`
- `splits/val.csv`
- `splits/test.csv`
- 每个模型的 config。
- 每个模型的 validation metrics。
- 每个模型的 final test predictions。

### 8.3 Early Stopping

对 RNN、LSTM、Lightweight Transformer：

- Monitor: validation F1 或 validation loss。
- Patience: 3 epochs。
- Max epochs: 20。
- 保存 validation F1 最好的 checkpoint。

对 TinyBERT、DistilBERT：

- Epochs: 3-5。
- 每个 epoch 在 validation set 上评估。
- 保存 validation F1 最好的 checkpoint。

### 8.4 Multiple Seeds

最低要求：

- 每个模型至少跑 1 次完整实验。

满分导向建议：

- 每个模型跑 3 个 seeds：`42`, `123`, `2026`。
- 报告 mean +/- std。

如果时间不足：

- 至少对最终表现最好的两个模型和 LSTM 跑 3 seeds。

## 9. Evaluation Plan

### 9.1 Main Metrics

主指标：

- **F1-score**。

原因：

- 任务是灾害信息识别，false negative 和 false positive 都有实际影响。
- 数据不是完全 50/50，F1 比单纯 accuracy 更能反映 precision 和 recall 的平衡。

辅助指标：

- Accuracy。
- Precision。
- Recall。
- Confusion matrix。
- Training time。
- Inference time per sample，可选。
- Number of parameters，可选。

### 9.2 Result Table Template

| Model | Accuracy | Precision | Recall | F1 | Train Time | Notes |
|---|---:|---:|---:|---:|---:|---|
| Embedding + SimpleRNN | TBD | TBD | TBD | TBD | TBD | Neural sequential baseline |
| Embedding + LSTM | TBD | TBD | TBD | TBD | TBD | Gated recurrent model |
| Lightweight Transformer Encoder | TBD | TBD | TBD | TBD | TBD | Self-attention from scratch |
| TinyBERT 4L 312D | TBD | TBD | TBD | TBD | TBD | Small pretrained BERT |
| DistilBERT base uncased | TBD | TBD | TBD | TBD | TBD | Strong lightweight pretrained baseline |

### 9.3 Confusion Matrix Analysis

每个模型保存 confusion matrix：

| Prediction Type | Meaning |
|---|---|
| True Positive | 真实灾害 tweet 被正确识别 |
| True Negative | 非灾害 tweet 被正确识别 |
| False Positive | 非灾害 tweet 被误判为灾害 |
| False Negative | 真实灾害 tweet 被漏判 |

报告重点讨论：

- False Negative 在灾害应急中更危险，因为真实求助或灾害信息可能被漏掉。
- False Positive 会增加人工审核成本，但在应急场景中通常比漏判更可接受。
- 如果某模型 recall 高但 precision 低，可以讨论它更适合 high-sensitivity triage。

## 10. Error Analysis Plan

从 internal test set 中抽取错误案例，至少分析 8-12 条。

推荐分类：

| Error Type | Description | Expected Affected Models |
|---|---|---|
| Metaphor / figurative speech | 灾害词被比喻使用，不是真实灾害 | SimpleRNN, LSTM, Transformer |
| Keyword trap | 出现 `fire`, `crash`, `storm` 等词但语义无关 | SimpleRNN, LSTM |
| Too short / ambiguous | 文本太短，缺少判断上下文 | All models |
| News headline ambiguity | 像新闻标题，但不清楚是否真实报告 | All models |
| Noisy spelling / hashtags | 拼写、hashtag、缩写影响理解 | RNN, LSTM, Transformer |

错误分析表格模板：

| Tweet | True Label | Predicted Label | Model | Error Type | Explanation |
|---|---:|---:|---|---|---|
| TBD | TBD | TBD | TBD | TBD | TBD |

报告中重点比较：

- TinyBERT/DistilBERT 是否更少犯 metaphor 和 keyword trap 错误。
- Lightweight Transformer 是否因为缺少预训练而对小数据过拟合。
- LSTM 是否比 SimpleRNN 更稳定。

## 11. Hypotheses

实验前设定以下假设，报告中用结果验证或反驳。

| Hypothesis | Reason |
|---|---|
| H1: LSTM will outperform SimpleRNN. | LSTM 的门控结构更适合捕捉序列依赖并缓解梯度问题。 |
| H2: Lightweight Transformer may not consistently outperform LSTM. | 从零训练的 Transformer 需要更多数据，小数据场景下可能不稳定。 |
| H3: TinyBERT will outperform from-scratch models. | TinyBERT 使用预训练上下文表示，能更好处理歧义和短文本。 |
| H4: DistilBERT will achieve the best or near-best F1. | DistilBERT 比 TinyBERT 容量更大，同时仍保持轻量化。 |
| H5: BERT-based models will reduce keyword-trap errors. | 预训练模型更能根据上下文理解词义，而不是只依赖关键词。 |

## 12. Implementation Workflow

建议项目按以下阶段实现。

### 12.1 Stage 1: Repository Setup

创建 GitHub repository，并组织如下：

```text
repo/
├── README.md
├── requirements.txt
├── configs/
│   ├── simple_rnn.yaml
│   ├── lstm.yaml
│   ├── transformer.yaml
│   ├── tinybert.yaml
│   └── distilbert.yaml
├── data/
│   ├── raw/
│   ├── processed/
│   └── splits/
├── notebooks/
│   └── eda.ipynb
├── src/
│   ├── data.py
│   ├── preprocessing.py
│   ├── models/
│   │   ├── rnn.py
│   │   ├── lstm.py
│   │   ├── transformer.py
│   │   └── hf_classifier.py
│   ├── train.py
│   ├── evaluate.py
│   └── utils.py
├── results/
│   ├── metrics/
│   ├── predictions/
│   ├── confusion_matrices/
│   └── figures/
└── report_assets/
    ├── workflow.png
    ├── model_comparison.csv
    └── error_analysis.csv
```

### 12.2 Stage 2: Data Preparation

Tasks:

- Download Kaggle dataset。
- Load `train.csv`。
- Inspect missing values in `text`, `keyword`, `location`。
- Plot class distribution。
- Create 8:1:1 stratified split。
- Save split files for reproducibility。

Deliverables:

- `data/splits/train.csv`
- `data/splits/val.csv`
- `data/splits/test.csv`
- class distribution table。
- text length distribution figure。

### 12.3 Stage 3: Model Training

Training order:

1. `Embedding + SimpleRNN`
2. `Embedding + LSTM`
3. `Lightweight Transformer Encoder`
4. `huawei-noah/TinyBERT_General_4L_312D`
5. `distilbert/distilbert-base-uncased`

Reason:

- 先跑简单模型，快速验证数据 pipeline。
- 再跑 Transformer 和 BERT 类模型，减少调试成本。

Deliverables:

- 每个模型的 best checkpoint。
- validation metrics。
- internal test metrics。
- training logs。
- test predictions。

### 12.4 Stage 4: Evaluation and Analysis

Tasks:

- 生成最终 comparison table。
- 生成 confusion matrices。
- 计算 training time。
- 抽取错误案例。
- 对比模型优缺点。
- 解释结果是否支持 hypotheses。

Deliverables:

- `results/metrics/model_comparison.csv`
- `results/confusion_matrices/*.png`
- `results/predictions/*.csv`
- `report_assets/error_analysis.csv`

### 12.5 Stage 5: Report and Presentation

Tasks:

- 按 assignment guide 写报告。
- 报告中只解释 code workflow，不粘贴完整代码。
- 加入 GitHub URL。
- 加入 AI acknowledgement。
- 准备 4 分钟 presentation。

Deliverables:

- Final report PDF。
- Presentation slides 或 video。
- GitHub repository。

## 13. Report Structure Plan

严格采用 assignment suggested structure。

### 13.1 Cover Page

包含：

- Project title。
- 所有组员姓名。
- 所有组员 Student ID。

### 13.2 Abstract

150-200 words：

- 现实问题。
- 数据集。
- 5 个模型。
- 8:1:1 split。
- 主指标 F1。
- 主要发现。

### 13.3 Introduction

目标：

- 清楚定义灾害推文真实性识别问题。
- 说明现实影响。
- 说明为什么 NLP 适合该问题。
- 提出研究问题。

必须覆盖：

- 社交媒体灾害监测价值。
- 人工筛选困难。
- 自动分类系统的实际意义。
- 本项目比较轻量模型的目的。

### 13.4 Background / Challenges

至少 3 个挑战，建议写 4 个：

1. Short and context-limited tweets。
2. Metaphor and semantic ambiguity。
3. Noisy social media language。
4. Misleading disaster keywords and unreliable metadata。

每个挑战都要说明：

- 技术原因。
- 对模型预测的影响。
- 后文方法如何处理或缓解。

### 13.5 Methodology

内容：

- 任务定义。
- 数据划分。
- preprocessing。
- 5 个模型结构。
- 每个模型的 theoretical justification。
- 为什么使用 F1 作为主指标。

建议强调模型层次：

```text
SimpleRNN -> LSTM -> Transformer from scratch -> TinyBERT -> DistilBERT
```

### 13.6 Experiment Results

内容：

- 数据统计。
- 实验设置。
- 训练参数。
- 主结果表格。
- confusion matrix。
- error analysis。
- efficiency comparison。
- GitHub repo link。

### 13.7 Conclusion

内容：

- 哪个模型表现最好。
- 结果如何回答研究问题。
- BERT 类模型是否值得使用。
- TinyBERT 与 DistilBERT 的效率/性能权衡。
- 项目限制。
- 未来工作。

### 13.8 Team Member Contribution

使用表格说明每位成员贡献。

### 13.9 References

至少引用：

- Kaggle dataset。
- SimpleRNN/LSTM 相关基础来源或教材/论文。
- Transformer paper。
- BERT paper。
- DistilBERT paper/model card。
- TinyBERT paper/model card。
- 1-2 篇 disaster tweet classification 或 crisis informatics 相关研究。

## 14. Presentation Plan

总时长：4 分钟。

| Time | Slide | Content |
|---:|---|---|
| 0:00-1:00 | Problem | 灾害期间社交媒体信息筛选问题、现实影响、任务定义 |
| 1:00-2:00 | Method | 数据集、8:1:1 split、5 个模型结构层次 |
| 2:00-3:00 | Results | 主结果表格、最佳模型、F1/Recall 解释 |
| 3:00-4:00 | Conclusion | 主要发现、错误分析、限制、组员贡献 |

Slides 原则：

- 不展示完整代码。
- 每页只放一个核心结论。
- 用一张模型比较表讲结果。
- 用一张 workflow 图讲实验流程。
- 用 1-2 个错误案例说明模型局限。

## 15. Expected Findings

预期结果趋势：

```text
SimpleRNN < LSTM <= Lightweight Transformer < TinyBERT <= DistilBERT
```

但需要谨慎表述：

- Lightweight Transformer 从零训练，不一定超过 LSTM。
- TinyBERT 可能接近 DistilBERT，但训练更快、参数更少。
- DistilBERT 可能 F1 最高，但成本更高。
- 如果 LSTM 表现接近 Transformer，这是合理现象，因为数据较小且文本较短。

报告中不要只说“BERT is best”，而应解释：

- 是否因为预训练语义知识。
- 是否减少了 metaphor/keyword trap 错误。
- 是否在 recall 上更适合灾害 triage。
- 是否值得付出额外计算成本。

## 16. Risk Management

| Risk | Impact | Mitigation |
|---|---|---|
| Kaggle `test.csv` 无标签 | 无法直接评估官方 test | 从 `train.csv` 做 8:1:1 internal split |
| 数据量较小，Transformer 过拟合 | Transformer 结果可能不稳定 | 使用 dropout、early stopping、较小模型、validation F1 选 checkpoint |
| TinyBERT 效果不如预期 | BERT 类模型优势不明显 | 同时跑 DistilBERT，分析轻量化与性能权衡 |
| RNN/LSTM 与 BERT tokenizer 不同 | 比较可能不完全公平 | 明确说明 word-level tokenizer vs pretrained subword tokenizer 是方法差异的一部分 |
| 相似度过高 | Turnitin 扣分 | 所有文字用自己的语言写，引用统一标注，加入 AI acknowledgement |
| 训练结果随机波动 | 结论不稳定 | 固定 seed；如时间允许跑 3 seeds |

## 17. Success Criteria

实验成功的最低标准：

- 成功下载并划分数据。
- 5 个模型全部训练完成。
- 每个模型都有 internal test metrics。
- 至少输出 Accuracy、Precision、Recall、F1。
- 有最终 comparison table。
- 有 confusion matrix。
- 有至少 8 条错误案例分析。
- GitHub repo 可运行。
- README 清楚说明复现实验步骤。

满分导向标准：

- 每个模型的选择都有理论 justification。
- 至少 3 个技术挑战与模型方法形成对应关系。
- 结果分析不仅比较分数，还解释原因。
- 讨论 false negative 和 false positive 在灾害场景中的现实意义。
- 比较 TinyBERT 和 DistilBERT 的性能/效率 trade-off。
- 报告中明确说明 Kaggle 官方 `test.csv` 无标签，因此使用 internal test set。

## 18. Final Checklist

### Data

- [ ] Kaggle dataset downloaded。
- [ ] `train.csv` loaded successfully。
- [ ] Label distribution checked。
- [ ] 8:1:1 stratified split completed。
- [ ] Split files saved。

### Models

- [ ] `Embedding + SimpleRNN` trained。
- [ ] `Embedding + LSTM` trained。
- [ ] `Lightweight Transformer Encoder` trained。
- [ ] `huawei-noah/TinyBERT_General_4L_312D` fine-tuned。
- [ ] `distilbert/distilbert-base-uncased` fine-tuned。

### Evaluation

- [ ] Accuracy calculated。
- [ ] Precision calculated。
- [ ] Recall calculated。
- [ ] F1-score calculated。
- [ ] Confusion matrices generated。
- [ ] Model comparison table completed。
- [ ] Error analysis completed。
- [ ] Training time recorded。

### Report

- [ ] Problem and impact clearly justified。
- [ ] At least 3 challenges analysed in depth。
- [ ] Theoretical justification provided for each model。
- [ ] Implementation workflow described without full code dump。
- [ ] GitHub URL included。
- [ ] AI acknowledgement included。
- [ ] References formatted consistently。

### Presentation

- [ ] 4-minute structure prepared。
- [ ] Problem explained in 1 minute。
- [ ] Solution explained in 1 minute。
- [ ] Results explained in 1 minute。
- [ ] Conclusion and contributions explained in 1 minute。

