# Lab 01 — Sentiment Analysis Using Traditional Machine Learning

**Status:** Implementation prepared; Colab execution and results verification pending.

## 1. Laboratory Session
PUSL3205 — Large Language Models and Generative AI | Lab 01

## 2. Objective
Practice basic NLP through text preprocessing, feature extraction and traditional binary sentiment classification.

## 3. Tasks and Implementation
[Open the notebook in Colab](https://colab.research.google.com/github/ahamedjuraiz/PUSL3205-LLM-Practical-Portfolio/blob/main/Lab-01-Machine-Learning/notebooks/sentiment-analysis.ipynb) | [Source notebook](notebooks/sentiment-analysis.ipynb)

The notebook covers all eight tasks from Lab Sheet 1: downloading/loading the dataset, cleaning and comparing text, exploring both classes and frequent words, splitting data, Bag-of-Words, model training, accuracy/precision/recall/F1 evaluation, and new sentence predictions.

The additional TF-IDF comparison addresses the lab topic. Logistic regression and Linear SVM are compared with both representations. Exact cleaned-text duplicates and conflicting-label groups are removed before splitting. An 80/20 stratified split and five-fold training cross-validation are used; the test set is held out. A majority baseline provides context.

Run all cells in a Colab CPU runtime. The notebook records package versions and generates CSV metrics and PNG figures in lab01_results.

## 4. Results and Evidence
Pending actual execution. The notebook is currently unexecuted. Save its outputs and record the measured values here.

## 5. Observations

### Troubleshooting log
The first Colab execution downloaded the UCI archive successfully but failed while unpacking a text segment without a tab label (`ValueError`). The parser was revised to preserve embedded Unicode separators, handle continuation lines, and validate all 1,000 records per source and their class balance. The revised code still requires execution verification.

Pending actual execution and interpretation. Discuss cleaning trade-offs, frequent words, comparison results, errors and limitations.

## 6. Learning Outcomes
To be completed from actual practical experience.

## References
- Kotzias et al. (2015). Sentiment Labelled Sentences [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C57604
- [Dataset](https://archive.ics.uci.edu/dataset/331/sentiment+labelled+sentences)
- [Scikit-learn text feature extraction](https://scikit-learn.org/stable/modules/feature_extraction.html#text-feature-extraction)
- [Scikit-learn model evaluation](https://scikit-learn.org/stable/modules/model_evaluation.html)
