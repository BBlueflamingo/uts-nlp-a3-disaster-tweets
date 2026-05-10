# Dataset Sources

## Official Dataset

- Dataset: Natural Language Processing with Disaster Tweets
- Official Kaggle page: https://www.kaggle.com/competitions/nlp-getting-started/data
- Task: Binary classification of whether a tweet reports a real disaster.
- Main labelled file: `train.csv`
- Official Kaggle `test.csv` has no `target` labels, so this project uses an 8:1:1 stratified split from `train.csv` for train, validation, and internal test evaluation.

## Local Download Status

Kaggle CLI authentication was not available on this machine because no `kaggle.json` credential file was found. To keep the project moving, the local raw CSV files were downloaded from a public GitHub mirror of the same Kaggle competition data:

- Mirror repository: https://github.com/hrithickcodes/Disaster-Tweets-Classification
- Local labelled data: `data/raw/train.csv`
- Local Kaggle-style unlabeled data: `data/raw/test.csv`

Before final submission, if possible, verify the files against a direct Kaggle download from the official page.

## Official Kaggle Download Command

After adding Kaggle credentials to `~/.config/kaggle/kaggle.json` or `~/.kaggle/kaggle.json` and accepting the competition rules on Kaggle, the official files can be downloaded with:

```bash
conda run -n torch121 kaggle competitions download -c nlp-getting-started -p data/raw --force
```

Then unzip the downloaded archive in `data/raw/` and rerun:

```bash
conda run -n torch121 python src/prepare_data.py
```
