# 3rd-Place Solution Overview

- **Author:** Evgeny Nekrasov
- **Date:** 2018-01-24T13:45:16.563Z
- **Topic ID:** 48207
- **URL:** https://www.kaggle.com/competitions/statoil-iceberg-classifier-challenge/discussion/48207
---

First of all, I want to thanks organizers and all those who contributed to the kernels and forum discussions. Congrats to winners!


Here is a brief summary of my final solution:

1. I trained 7 ANNs on images. To prevent overfitting and get smooth predictions, I trained all ANNs in a stacking way using 5 folds and 30 repeats. The difference between ANNs was in architecture, data normalization/preprocessing, and data augmentation.
2. I mixed ANNs predictions using xgboost. It was also in a stacking way using 7 folds and 1000 repeats.
3. I also used a spatial model. As described in https://www.kaggle.com/brassmonkey381/viewing-leak-and-machine-images 'inc_angle' contains a valuable information: objects with the same 'inc_angle' have the same label in most cases. I performed deeper analysis of 'inc_angle' and found a lot of other interesting things. In many cases objects have label as neighborhood in terms of 'inc_angle'. An object with no neighbors in some radius in ~90% cases is a ship, maybe it is because icebergs moves as groups of debris. I extracted nearest neighbors features from 'inc_angle' and made prediction on this features using xgboost in a stacking way using 5 folds and 1000 repeats.
4. Thus there were two predictions: ANNs mix based on image data and spatial model based on 'inc_angle' neighborhood, this predictions must be independent. Accordingly, I mixed ANNs mix predictions and spatial model predictions using formula for independent probabilities: p = p1*p2 / ( p1*p2 + (1-p1)*(1-p2) ). This mix has scores: 0.0921 public, 0.0871 private.
5. I retrained 5 best ANNs using pseudo-labeling, because I had no time to retrain last 2 ANNs(
6. I mixed ANNs pseudo-labeling predictions using xgboost. It was also in a stacking way using 7 folds and 1000 repeats.
7. I retrained spatial model using pseudo-labeling.
8. I mixed ANNs pseudo-labeling mix predictions and spatial model pseudo-labeling predictions using formula for independent probabilities, and got the final submit. There were some minor variants of final mixing (ANNs mixing, clipping, spatial model parameters), the best of my mixes got 0.0853 in private, but I didn't select it for final scoring(


A more detailed description will be later.