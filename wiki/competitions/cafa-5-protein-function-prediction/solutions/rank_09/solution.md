# Public 9th/Private 331st Place Solution - A Non-Bioinformatician's Journey in CAFA

- **Author:** ISAKA Tsuyoshi
- **Date:** 2023-08-22T10:32:33.890Z
- **Topic ID:** 433603
- **URL:** https://www.kaggle.com/competitions/cafa-5-protein-function-prediction/discussion/433603
---

# 1. Public 9th/Private 331st Place Solution -  A Non-Bioinformatician's Journey in CAFA

First and foremost, I would like to express my gratitude to my teammates, the organizers, Kaggle's management team, and everyone who participated with us. Through this contest, I have fallen in love with CAFA. I'm looking forward to CAFA6.
I will introduce our best CV solution. Unlike many top Kagglers, we are not bioinformaticians, so our focus is on machine learning.

# 2. Competition Overview and Impressions
- This competition is a multi-target task to predict biological functions (multiple) for each protein.
- An extremely imbalanced dataset where most labels exist less than 1%.
- A complex competition metric, considering Information Accumulation IA for the maximum F-value.
- As many participants felt, this competition was challenging. Conversely, hard work can make a difference.

# 3. Data

## 3.1 X(N, M): Explanatory Variables (Embedding Representation & Features)
- Created data
  - Embedding representations: ESM2, T5, ProtBERT, SGT, etc.
  - Features: Physicochemical properties calculated from amino acid sequences using BioPython, Levenshtein distance, Species, time information features obtained from the UniProt database, is_common, annotation scores, etc.
  - Reduction of embedding representations and features to 3 dimensions using t-SNE/UMAP.
- Data type: Converted to float32 (to save memory).
- Preprocessing
  - Combination of standardization, MinMax transformation, logarithmic transformation, interquartile range transformation, clipping, etc., based on the distribution of each feature.
  - Concatenation of numerous embedding representations and features for training.
- Feature selection
    - Removal of features with std less than 0.1 (excluding originally small values such as amino acid sequence ratios).
    - Removal of one of the features if corr is 0.95 or higher.
    - Removal of features with too different distributions between train/test.
    - Feature removal relying on TabNet importance and experience.
- Examples of used datasets
  - X0: tSVD2048(ESM2, T5, Species) + time features from UniProt + annotation score + is_common + UMAP(Species) + UMAP(ProtBERT) + UMAP(Levenshtein distance)
  - X1: ESM
  - X2: T5+Species

## 3.2 y(N, K): Target Variables & Labels
- Updated some y labels using the UniProt database.
- For groups with identical amino acid sequences, if one is 1, others are also assigned 1.
- y is int8, labels are converted to "<U10" data type (to save memory).
- GO terms are extracted in the order of IA × frequency, with 1100, 300, 850 items for BP, CC, MF, respectively.

## 3.3 ids: Index
- Removed one duplicate in test_ids.
- Sorted train_ids, test_ids alphabetically (to handle all data in the same format!).
- Indices for multi-label stratified cross-validation are saved in pickle (to save computation time).

# 4. Validation Method
- In this contest, the validation method was one of the essential elements. In conclusion, we used multi-target stratified cross-validation.
- Averaged across k=4,5,6 splits in cross-validation. This not only increases robustness but also improves CV by +0.03-0.04!
- In the competition's IA-weighted maximum F-value, we used 1100, 300, 850 GO terms for BP, CC, MF, respectively, for training, and 5000, 2079, 4609 GO terms for evaluation. This brings us closer to the leaderboard scoring calculated for all GOs.
- Trials and errors until the exploration of other validation methods
  - First, we attempted to split by time series. We used the UniProt API to obtain the creation date for each ID. Ultimately, we did not proceed with time-series splitting.
  - Next, we evaluated the difference between train and test using adversarial validation. LightGBM and XGBoost had strange AUC values below 0.2, but MLP had an AUC of 0.5. This reaffirmed that embedding representations are suitable for MLP. Since the AUC was 0.5, we hypothesized that the distributions of train and test were not significantly different.
  - Based on the above adversarial validation results, we switched to making cross-validation more robust. Initially, we used random cross-validation.
  - However, since it's imbalanced data, we switched to multi-label stratified cross-validation. In conclusion, this was the best.
  - For tuning the model validation system, checks for ① consistency of local tests (no significant variations in errors between folds), ② correlation between local validation scores and leaderboard were necessary. ① is fine. For ②, since the number of IDs used in the public leaderboard was estimated to be around 60, we lowered the priority.
  - In multi-label stratified cross-validation, we calculated the IA-weighted MSE for the ratio of labels considered, but eventually, we targeted all GOs for stratification.

# 5. Models
The models were inspired by the top solutions of [this competition](https://www.kaggle.com/competitions/lish-moa/overview). Additionally, we used basic models for diversity.
- MLP: Multiple dataset patterns were input to create diverse MLPs.
- 1D-CNN: Ensemble member.
- TabNet: Used only for feature selection.
- knn: Ensemble member.
- Ridge: Was an ensemble member but the weight became 0.


Example of weighted CV highest: Aspect, [MLP(X0), MLP(X1), MLP(X2), knn, 1D-CNN]=CV score
- BP, [0.8, 0.1, 0.1, 0.3, 0.3]=0.5589730655644398
- CC, [0.6, 0.12, 0.16, 0.12, 0.05]=0.6453054780984085
- MF, [0.6, 0.12, 0.16, 0.12, 0.05]=0.6771821551

Correlation matrix calculated from CC's test predictions (other aspects, train predictions were also able to create diverse models)
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F5927283%2Fc864fe0de0aeb2a8f15e206b1e01fbb2%2F2023-08-22%20195144.png?generation=1692701663574782&alt=media)