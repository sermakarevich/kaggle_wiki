# 2nd Place Solution  -  tmp's part ( code updated )

- **Author:** tmp
- **Date:** 2022-11-16T09:57:02.990Z
- **Topic ID:** 366476
- **URL:** https://www.kaggle.com/competitions/open-problems-multimodal/discussion/366476

**GitHub links found:**
- https://github.com/baosenguo/Kaggle-Open-Problems-Multimodal-Single-Cell-Integration-2nd-Place-Solution

---

First of all, thanks to organizers for hosting this interesting biological competition, and thanks to my teammates @senkin13.   Senkin and I used quite different methods, which enables us to obtain a better blending result.

I will mainly introduce some important parts in my solution, and some of these simple tricks might be part of the reasons why we remain stable in the leaderboard ( Public 1st 😄; Private 2nd 😂).  Congratulations on winning 1st place @shujisuzuki65  !

---

# CITEseq

## Preprocessing

This pp pipeline is different from the method commonly used in single-cell omics.  It is more like a combination. 
1. using raw count: 
     there are many ways in pp,  so we start with the original one.
2. normalization: 
sample normalization by mean values over features
3. transformation:  
sqrt transformation
4. standardization: 
    sample z-scor
    feature z-score
5. batch-effect correction: 
take "day" as batch,  for each batch, we calculate the column-wise median to get a "median-sample" representing the batch, and then subtract this sample from each sample in this batch.  This method may not bring much improvement, but it is simple enough to avoid risks. 

## Feature engineering

1. decomposition
pca (64)
ipca (128)
factor analysis (64) 
It would be strange if only pca could work. Using more decomposition features boost cv & lb.
2. features selection 
Compared with selecting features that are highly correlated to the target in the whole dataset, I prefer to select features that show stable correlation with the target in each group (donor-day) even if the pcc is slightly lower.  Consistent associations are more likely to be genuine.
In addition, some features with the same name as the target are included by relaxing the pcc threshold. 
3. cell-type (one-hot)

## Modelling
1. mlp
 (single model with 1 seed - public 0.815;  private 0.772)

2. lgb
gbdt / dart

## Local CV
1. We used a simple random 5-fold for both cite and multi tasks, and cv shows good consistency with lb.
2. We are also worried about the impact of batch effect mainly caused by the new day (the impact of donor can be tested by pub lb), therefore, we use cv split by day to verify the above parts and got the consistent conclusion.  But this is only used for proof of concept,  the final submission is the bleding of random kfold results. 

# Multiome
 There is nothing special in preprocessing and modeling. Only feature engineering part might be different.  
(although this is not included in the final selected submission) 

## Feature engineering
1. pca (64) 
2. chromosome feature
2.1 features are grouped according to their chromosomes, and only chromosomes containing > 100 features are retained. 
2.2 features on each chromosome are divided into 3 groups according to their position on chromosome, then calculate mean, proportion of non-zero feautres and mean of non-zero value in each group.
2.3 features on each chromosome are divided into 2 groups according to their position on chromosome, implement pca (2-dims) in each group.
3. binary pca and chromosome feature
after binarization, use the same method as above to obtain features of the binarized version.

# Code
code uploaded:
https://github.com/baosenguo/Kaggle-Open-Problems-Multimodal-Single-Cell-Integration-2nd-Place-Solution