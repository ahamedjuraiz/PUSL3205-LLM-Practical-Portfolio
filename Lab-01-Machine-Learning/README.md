# Lab 01 — Sentiment Analysis Using Traditional Machine Learning

**Status:** Practical implementation complete; all 11 code cells executed successfully, results and supporting evidence verified. Reflection draft prepared for student review.

## 1. Laboratory Session
PUSL3205 — Large Language Models and Generative AI | Lab 01

## 2. Objective
Practice basic NLP through text preprocessing, feature extraction and traditional binary sentiment classification.

## 3. Tasks and Implementation
[Open in Colab](https://colab.research.google.com/github/ahamedjuraiz/PUSL3205-LLM-Practical-Portfolio/blob/main/Lab-01-Machine-Learning/notebooks/sentiment-analysis.ipynb) | [Executed notebook](notebooks/sentiment-analysis.ipynb)

All eight required tasks are covered: dataset loading, cleaning and text comparison, exploration of both classes and frequent words, train/test splitting, Bag-of-Words, model training, evaluation using accuracy/precision/recall/F1, and new sentence predictions. TF-IDF is additionally included because it appears in the lab topic.

The official UCI dataset contains 3,000 examples, with 500 positive and 500 negative reviews from each of Amazon, IMDb and Yelp. Cleaning removed 30 same-label duplicates, leaving 2,970 examples (1,484 negative and 1,486 positive). There were no missing values, empty cleaned sentences or conflicting-label groups. A stratified 80/20 split gave 2,376 training and 594 test examples; both feature representations used 4,560 training vocabulary terms. Four fixed pipelines were compared using five-fold stratified training cross-validation with seed 42. Selection used mean positive-class F1, not test metrics.

**Environment:** Colab CPU; Python 3.13.18, NumPy 2.4.6, pandas 2.2.3, NLTK 3.9.1, scikit-learn 1.6.1, Matplotlib 3.10.0, Seaborn 0.13.2. Run all cells in order.

## 4. Results and Evidence

[Task verification checklist](assessment-checklist.md) | [Results index](results/README.md) | [Visual evidence gallery](screenshots/README.md) | [Execution transcript](results/execution_transcript.txt)

| Model | CV F1 | Test accuracy | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|
| Majority baseline | — | 0.5000 | 0.5000 | 1.0000 | 0.6667 |
| BoW + Logistic Regression | 0.8024 | 0.8586 | 0.8711 | 0.8418 | 0.8562 |
| BoW + Linear SVM | 0.7973 | 0.8434 | 0.8493 | 0.8350 | 0.8421 |
| TF-IDF + Logistic Regression | 0.8046 | 0.8418 | 0.8464 | 0.8350 | 0.8407 |
| **TF-IDF + Linear SVM** | **0.8203** | **0.8620** | 0.8644 | 0.8586 | **0.8615** |

Precision, recall and F1 refer to positive class 1. The selected model's confusion matrix (actual rows, predicted columns; negative then positive) is:

| Actual / predicted | Negative | Positive |
|---|---:|---:|
| Negative | 257 | 40 |
| Positive | 42 | 255 |

The executed notebook contains the class distribution, sentence length and frequent-word charts, classification reports, four confusion matrices, comparison chart, eight unseen predictions and error analysis. All 11 code cells ran without errors. [Original execution commit](https://github.com/ahamedjuraiz/PUSL3205-LLM-Practical-Portfolio/commit/ce93df38cb1ece5e877a24c8d3629a00bbd35d05).

The [results folder](results/README.md) contains all four original notebook output charts, CSV copies of displayed metrics and predictions, the displayed sample of misclassifications, and environment versions. The original runtime ZIP and full misclassification CSV have not been retrieved. The [screenshots folder](screenshots/README.md) documents the distinction between notebook output images and actual Colab screenshots.

### Model comparison chart

![Held-out model comparison](results/model_comparison.png)

*Original notebook output comparing the sentiment classification models.*

## 5. Observations

- Cleaning standardized capitalization, punctuation and spacing while preserving negation; the remaining "s" token shows a contraction-handling limitation.
- Negative text frequently contained "not", "bad" and "no"; positive text frequently contained "great", "good", "best" and "love". Shared domain vocabulary appeared in both classes.
- TF-IDF + Linear SVM led the training CV and held-out accuracy/F1 comparison. Its accuracy advantage over BoW + Logistic Regression was only two correct predictions, not established statistical superiority.
- The selected classifier misclassified 82/594 test sentences. All four models handled the straightforward custom examples and "I would not recommend this product." correctly, but failed on "The service was not bad at all." and the sarcastic charger example. A binary classifier cannot explicitly represent mixed sentiment.
- Future improvements could compare n-grams and contextual models, evaluate repeated splits or cross-domain generalization, and investigate contraction processing.

### Troubleshooting
The first Colab run downloaded the archive but failed with a ValueError while unpacking a text segment without a tab label. The parser was revised to split on physical newline boundaries and validate each source's 1,000 records and 500/500 class balance. The subsequent run succeeded with zero continuation lines joined and all 3,000 expected records.

## 6. Learning Outcomes
The activity demonstrates text cleaning, exploratory NLP, sparse BoW and TF-IDF representations, supervised classification, stratified evaluation and cross-validation, interpretation of performance metrics and confusion matrices, leakage prevention, reproducibility and critical analysis of model limitations. See Section 12 of the [executed notebook](notebooks/sentiment-analysis.ipynb) for the evidence-based reflection draft.

## References
- Kotzias et al. (2015). Sentiment Labelled Sentences [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C57604
- [Dataset](https://archive.ics.uci.edu/dataset/331/sentiment+labelled+sentences)
- [Scikit-learn text feature extraction](https://scikit-learn.org/stable/modules/feature_extraction.html#text-feature-extraction)
- [Scikit-learn model evaluation](https://scikit-learn.org/stable/modules/model_evaluation.html)
