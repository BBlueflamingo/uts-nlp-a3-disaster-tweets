# Emergency Social Media Triage with Lightweight NLP Models

UTS NLP — Assignment 3 — Project Development.

A unified benchmark of five lightweight NLP architectures for **real-disaster
tweet classification**, comparing how gating, self-attention, pretraining, and
pretrained-model size each contribute to F1 on the Kaggle Disaster Tweets
dataset.

## Team Members

| Name | Student ID |
|---|---:|
| Kaiyue Zhong | 25647470 |
| Yilidana Yiliyaer | 13670981 |
| Jinghao Xiao | 25240490 |

## Task

Binary classification of an English tweet:

- `0` — non-disaster (joke, metaphor, news retweet, unrelated)
- `1` — real disaster report

## Dataset

- Source: Kaggle, *Natural Language Processing with Disaster Tweets*
  (https://www.kaggle.com/competitions/nlp-getting-started/data).
- 7,613 labelled English tweets, original 57:43 ratio between non-disaster and
  real-disaster classes.
- The official Kaggle `test.csv` is unlabelled (reserved for the leaderboard),
  so all reported metrics are computed on an **internally held-out test set**:
  the labelled `train.csv` is split 8:1:1 with `sklearn.train_test_split`,
  stratified on the `target` column, with `random_state=42`.

| Split | Rows | Label 0 | Label 1 | Label 0 ratio | Label 1 ratio |
|---|---:|---:|---:|---:|---:|
| Train (80%) | 6,090 | 3,473 | 2,617 | 57.03% | 42.97% |
| Validation (10%) | 761 | 434 | 327 | 57.03% | 42.97% |
| Internal Test (10%) | 762 | 435 | 327 | 57.09% | 42.91% |

## Models Compared

| # | Model | Params | Pretrained? |
|---|---|---:|---|
| 1 | Embedding + SimpleRNN | 1.01 M | No |
| 2 | Embedding + LSTM | 1.04 M | No |
| 3 | Lightweight Transformer Encoder (2 layers, 4 heads) | 1.55 M | No |
| 4 | TinyBERT (`huawei-noah/TinyBERT_General_4L_312D`) | 14.35 M | Yes |
| 5 | DistilBERT (`distilbert/distilbert-base-uncased`) | 66.96 M | Yes |

## Results Summary (Internal Test Set, 762 tweets)

| Model | Accuracy | Precision | Recall | F1 | Train Time | Params |
|---|---:|---:|---:|---:|---:|---:|
| SimpleRNN | 72.05% | 69.39% | 62.39% | 65.70% | 2.47 s | 1.01 M |
| LSTM | 75.85% | 74.57% | 66.36% | 70.23% | 2.37 s | 1.04 M |
| Lightweight Transformer | 75.07% | 71.08% | 70.64% | 70.86% | 7.32 s | 1.55 M |
| TinyBERT | 82.55% | 84.64% | 72.48% | 78.09% | 12.13 s | 14.35 M |
| **DistilBERT** | **84.12%** | **85.52%** | **75.84%** | **80.39%** | 62.31 s | 66.96 M |

Headline finding: **TinyBERT recovers 97.1% of DistilBERT's F1 with only 21.4%
of its parameters and 19.5% of its training time**, making it the most
deployable option in resource-constrained emergency-monitoring settings.

## Environment

- Python 3.10+
- Conda environment used during development: `torch121`
- PyTorch `2.6.0+cu118`
- Transformers `4.54.1`
- pandas `2.3.3`, scikit-learn `1.7.2`, matplotlib, seaborn, tqdm, pyyaml

A working CUDA GPU is recommended but not required (the from-scratch models
run on CPU in minutes; BERT-class fine-tuning is faster on a GPU). Our
experiments ran on a single NVIDIA RTX A5500 (24 GB).

## Reproduce

```bash
# 0. Clone the repo and enter the project root
git clone https://github.com/BBlueflamingo/uts-nlp-a3-disaster-tweets.git
cd uts-nlp-a3-disaster-tweets

# 1. (Optional) Create a fresh conda environment
conda create -n torch121 python=3.10 -y
conda activate torch121
pip install -r requirements.txt   # if provided
# or install manually:
# pip install torch transformers pandas scikit-learn matplotlib seaborn tqdm pyyaml

# 2. Verify environment
python src/verify_environment.py

# 3. Place Kaggle CSVs under data/raw/ if not already present
#    (train.csv and test.csv from the Kaggle competition page)

# 4. Generate the 8:1:1 stratified split
python src/prepare_data.py

# 5. Run the five experiment notebooks in order
#    (each writes its metrics, predictions, and best checkpoint)
jupyter notebook notebooks/01_simple_rnn_preprocessing.ipynb
jupyter notebook notebooks/02_lstm.ipynb
jupyter notebook notebooks/03_lightweight_transformer.ipynb
jupyter notebook notebooks/04_tinybert.ipynb
jupyter notebook notebooks/05_distilbert.ipynb

# 6. Aggregate metrics, generate figures and qualitative error tables
jupyter notebook notebooks/06_results_visualization.ipynb
```

Random seeds: data split uses `random_state=42`; model training uses
`seed=25240490`. All five models share the same split and seed.

## Repository Layout

```
.
├── README.md
├── .gitignore
├── ASSIGNMENT_FULL_MARK_GUIDE.md       # team-internal rubric mapping
├── EXPERIMENT_PLAN.md                  # team-internal experiment plan
├── PREPARATION_STATUS.md               # progress log
├── DATASET_SOURCES.md                  # data download notes
│
├── configs/                            # per-model hyperparameters (YAML)
│   ├── simple_rnn.yaml
│   ├── lstm.yaml
│   ├── transformer.yaml
│   ├── tinybert.yaml
│   └── distilbert.yaml
│
├── data/
│   ├── raw/                            # Kaggle train.csv / test.csv
│   ├── splits/                         # 8:1:1 stratified split (seed 42)
│   └── processed/                      # cleaned CSVs and tokenised arrays
│
├── src/
│   ├── prepare_data.py                 # generates the 8:1:1 split
│   └── verify_environment.py           # checks dependencies and CUDA
│
├── notebooks/
│   ├── 01_simple_rnn_preprocessing.ipynb
│   ├── 02_lstm.ipynb
│   ├── 03_lightweight_transformer.ipynb
│   ├── 04_tinybert.ipynb
│   ├── 05_distilbert.ipynb
│   ├── 06_results_visualization.ipynb
│   ├── *.executed.ipynb                # versions with cell outputs preserved
│   └── bilingual/                      # bilingual (Chinese + English) copies
│
└── results/
    ├── metrics/                        # per-model and comparison CSV/JSON
    ├── predictions/                    # per-model test predictions and errors
    ├── confusion_matrices/             # per-model confusion-matrix figures
    └── figures/                        # all aggregated figures
```

## Notes

- Pretrained weights for TinyBERT and DistilBERT are **not** committed to
  this repository; they are fetched from the HuggingFace Hub the first time
  the BERT notebooks are run.
- The Kaggle dataset is subject to the competition's terms of use; this
  repository is for academic coursework only.

## Acknowledgement of AI Assistance

AI tools were used to assist with drafting, language refinement, code
debugging, and structural planning. All final decisions, experiments,
analysis, and interpretations were reviewed and validated by the team.
